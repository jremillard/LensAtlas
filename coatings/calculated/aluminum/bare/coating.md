# Bare aluminum mirror

<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->

- coating: aluminum/bare
- source: refractiveindex.info, 100 nm of aluminum
- type: metal-mirror
- layers: 1
- light comes from: air
- substrate: N-BK7
- response: 400 to 1000 nm in steps of 10 nm, 0 to 80 degrees in steps of 10, both sides
- confidence: medium
- read by: AI

Data: [coating.json](coating.json), [response.csv](response.csv)

## Description

The standard telescope mirror: an evaporated aluminum film without a protective layer.

## Layers

From the side the light comes from to the substrate.

| layer | substance | material or index | thickness (nm) | printed in the source |
|---|---|---|---|---|
| 1 | Al | Al | 100 | not from a source |

## Materials

The measured index of evaporated aluminum. The thickness of 100 nm is a choice; anything from about 60 nm up
is opaque and gives the same reflection.

## Expected results

None: the source prints no value to compare with.

## Confidence

Medium. No source with a printed reflection was compared, so nothing here is checked beyond the material
data. Old mirrors reflect less, and protected aluminum has another curve.
