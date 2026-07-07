import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const disclosure = z.enum(['published', 'not_published', 'unknown']);

const disclosedField = z.object({
  disclosure,
  value: z.number().nullable().optional(),
  note_de: z.string().optional(),
  note_en: z.string().optional(),
  note_fr: z.string().optional(),
});

const source = z.object({
  url: z.string().url(),
  title: z.string(),
  accessed: z.coerce.date(),
});

const facilities = defineCollection({
  loader: glob({ pattern: '**/*.yaml', base: './data/facilities' }),
  schema: z.object({
    id: z.string().regex(/^ch-[a-z]{2}-[a-z0-9-]+$/),
    name: z.string(),
    operator: z.string(),
    category: z.enum(['colo_global', 'colo_local', 'enterprise_large', 'enterprise_small']),
    status: z.enum(['operating', 'under_construction', 'planned', 'blocked', 'decommissioned']),
    canton: z.string().length(2),
    municipality: z.string(),
    location_precision: z.enum(['municipality', 'postal_code']),
    it_power_mw: z.number().positive().nullable(),
    commissioning_year: z.number().int().min(1980).max(2040).nullable(),
    cooling: z.enum(['air', 'water', 'direct_on_chip', 'immersion', 'hybrid', 'unknown']),
    heat_reuse: z.object({
      status: z.enum(['none', 'offer_obligation', 'agreed', 'operating', 'unknown']),
      partner: z.string().optional(),
      note_de: z.string().optional(),
      note_en: z.string().optional(),
    }),
    power_sourcing: disclosedField.optional(),
    water_use: disclosedField.optional(),
    pue: disclosedField.optional(),
    open_questions: z.array(z.object({ de: z.string(), en: z.string() })).default([]),
    sources: z.array(source).min(1),
    last_reviewed: z.coerce.date(),
  }),
});

const cantons = defineCollection({
  loader: glob({ pattern: '**/*.yaml', base: './data/cantons' }),
  schema: z.object({
    id: z.string().length(2),
    tier: z.enum(['base', 'extended', 'dossier']),
    regulation_level: z.enum(['dc_specific', 'muken_standard', 'in_revision', 'unverified']),
    rules: z.array(z.object({
      ref: z.string(),
      in_force_since: z.string().nullable().optional(),
      summary_de: z.string(),
      summary_en: z.string(),
      source: z.string().url(),
    })).default([]),
    politics: z.array(z.object({
      type: z.string(),
      ref: z.string(),
      status_de: z.string(),
      status_en: z.string(),
    })).default([]),
    note_de: z.string().nullable().optional(),
    note_en: z.string().nullable().optional(),
    last_reviewed: z.coerce.date(),
  }),
});

const stakeholders = defineCollection({
  loader: glob({ pattern: '**/*.yaml', base: './data/stakeholders' }),
  schema: z.object({
    id: z.string(),
    name: z.string(),
    type: z.enum(['operator', 'utility', 'authority', 'association', 'ngo', 'research', 'municipality']),
    role_de: z.string(),
    role_en: z.string(),
    url: z.string().url(),
  }),
});

export const collections = { facilities, cantons, stakeholders };
