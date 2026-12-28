# Bare aluminum mirror

- coating: aluminum/bare
- source: refractiveindex.info
- example: 100 nm of aluminum
- type: mirror, metal
- layers: 1
- in_front: 1
- behind: N-BK7
- range_nm: 400 to 1000
- angles_deg: 0 to 80
- step_nm: 10
- confidence: medium
- reading: AI

## Description

The standard telescope mirror: an evaporated aluminum film without a protective layer.

## Layers

From the air to the glass.

| layer | material | index | thickness_nm | printed |
|---|---|---|---|---|
| 1 | Al |  | 100 | not from a source |

## Materials

The measured index of evaporated aluminum. The thickness of 100 nm is a choice; anything from about 60 nm up
is opaque and gives the same reflection.

## Expected results

| id | quantity | over | nm | degrees | light | behind | match | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Confidence

Medium. No source with a printed reflection was compared, so nothing here is checked beyond the material
data. Old mirrors reflect less, and protected aluminum has another curve.
