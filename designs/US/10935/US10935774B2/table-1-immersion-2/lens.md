# Immersion microscope objective, 25x, numerical aperture 0.95, immersion index 1.4337, 12 elements

- lens: US10935774B2/table-1-immersion-2
- source: US10935774B2
- example: Table 1 in text.md, column for the immersion index 1.4337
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
Moving lenses adapt it to immersion liquids of different index; this is the setting for 1.4337.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.58.
- Field: not given in the text.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2688 | 3.5 | 1.9105 / 31.1 | patent surface 18 |
| 2 | 13.582 | 0.8 | 1.5848 / 40.6 | patent surface 17 |
| 3 | 3.8536 | 2.9 | 1.5395 / 74.3 | patent surface 16 |
| 4 | 4.1 | 4.492 | air | patent surface 15 |
| 5 | -4.5465 | 2.5 | 1.6969 / 56.0 | patent surface 14 |
| 6 | -4.5005 | 1 | 1.7617 / 27.4 | patent surface 13 |
| 7 | 15.481 | 5.5 | 1.5945 / 68.0 | patent surface 12 |
| 8 | -9.5052 | 0.169 | air | patent surface 11 |
| 9 | 17.8084 | 4.3 | 1.4399 / 94.5 | patent surface 10 |
| 10 | -24.1313 | 0.1 | air | patent surface 9 |
| 11 | 57.9314 | 1 | 1.6166 / 44.3 | patent surface 8 |
| 12 | 9.8344 | 6.448 | 1.4350 / 94.8 | patent surface 7 |
| 13 | -14.974 | 1 | 1.6539 / 55.6 | patent surface 6 |
| 14 | -32.0013 | 0.291 | air | patent surface 5 |
| 15 | 19.3463 | 4.044 | 1.4572 / 90.5 | patent surface 4 |
| 16 | -30.6624 | 0.161 | air | patent surface 3 |
| 17 | 8.4202 | 4.5 | 2.0117 / 28.1 | patent surface 2 |
| 18 | 16.524 | 5.711 | 1.4337 | patent surface 1 |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 5.711 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- The text prints a largest working distance of 5 mm and a numerical aperture of 0.95. The paraxial
  focus lies at the printed distance of the specimen within 0.005 mm.

## Notes

- The table is for 3 immersion liquids, with one column of distances for each. Each has a folder of
  its own here.
- The patent prints no focal length. It is 6.62 mm; with the usual Zeiss tube lens of 164.5 mm this
  is a magnification of 24.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
