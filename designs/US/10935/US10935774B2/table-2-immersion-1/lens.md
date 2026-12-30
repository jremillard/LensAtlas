# Immersion microscope objective, 25x, numerical aperture 1, immersion index 1.383, 12 elements

- lens: US10935774B2/table-2-immersion-1
- source: US10935774B2
- example: Table 2 in text.md, column for the immersion index 1.383
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.546074
- reading: AI

## Description

An immersion objective by Zeiss with a long working distance, for looking deep into cleared tissue.
Moving lenses adapt it to immersion liquids of different index; this is the setting for 1.383.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.074 nm.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 13.22.
- Field: not given in the text.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7674 | 5.121 | 1.9234 / 31.4 | patent surface 19 |
| 2 | 14.4551 | 0.455 | air | patent surface 18 |
| 3 | 24.0297 | 0.8 | 1.7434 / 32.0 | patent surface 17 |
| 4 | 4.1558 | 4.544 | air | patent surface 16 |
| 5 | -5.5445 | 2.5 | 1.5945 / 68.0 | patent surface 15 |
| 6 | -4.501 | 1.1 | 1.7231 / 29.3 | patent surface 14 |
| 7 | 14.9297 | 5.5 | 1.6969 / 56.0 | patent surface 13 |
| 8 | -10.7763 | 0.05 | air | patent surface 12 |
| 9 | 15.6458 | 4.553 | 1.4399 / 94.5 | patent surface 11 |
| 10 | -38.8374 | 0.05 | air | patent surface 10 |
| 11 | 24.413 | 3.103 | 1.4399 / 94.5 | patent surface 9 |
| 12 | -40.9197 | 1 | 1.6166 / 44.3 | patent surface 8 |
| 13 | 8.6591 | 6.345 | 1.4350 / 94.8 | patent surface 7 |
| 14 | -17.455 | 1 | 1.6413 / 42.2 | patent surface 6 |
| 15 | -33.4156 | 0.05 | air | patent surface 5 |
| 16 | 16.723 | 2.6 | 1.6969 / 56.0 | patent surface 4 |
| 17 | 52.2272 | 0.199 | air | patent surface 3 |
| 18 | 7.695 | 4.3 | 2.0117 / 28.1 | patent surface 2 |
| 19 | 16 | 5.171 | 1.383 | patent surface 1 |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 5.171 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- The text prints a largest working distance of 4.4 mm and a numerical aperture of 1. The paraxial
  focus lies at the printed distance of the specimen within 0.005 mm.

## Notes

- The table is for 2 immersion liquids, with one column of distances for each. Each has a folder of
  its own here.
- The patent prints no focal length. It is 6.608 mm; with the usual Zeiss tube lens of 164.5 mm this
  is a magnification of 24.9.
- The table was read by an AI from the text of the patent and traced before it was taken.
