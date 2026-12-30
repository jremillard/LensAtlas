# Immersion microscope objective, 25x, numerical aperture 1.05, immersion index 1.4556, 13 elements

- lens: US10935774B2/table-3-immersion-3
- source: US10935774B2
- example: Table 3 in text.md, column for the immersion index 1.4556
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.546074
- reading: AI

## Description

An immersion objective by Zeiss with a long working distance, for looking deep into cleared tissue.
Moving lenses adapt it to immersion liquids of different index; this is the setting for 1.4556.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 13.61.
- Field: not given in the text.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.7875 | 2.45 | 1.6522 / 33.6 | patent surface 21 |
| 2 | infinity | 0.1 | air | patent surface 20 |
| 3 | 7.4996 | 4.596 | 1.5945 / 68.0 | patent surface 19 |
| 4 | -48.3474 | 0.9 | 1.6166 / 44.3 | patent surface 18 |
| 5 | 4.665 | 1.25 | air | patent surface 17 |
| 6 | 9.999 | 0.6 | 1.6413 / 42.2 | patent surface 16 |
| 7 | 3.76 | 3.493 | air | patent surface 15 |
| 8 | -4.94 | 2.715 | 1.5973 / 67.4 | patent surface 14 |
| 9 | -3.9243 | 0.98 | 1.7617 / 27.4 | patent surface 13 |
| 10 | 16.0782 | 4.3 | 1.5945 / 68.0 | patent surface 12 |
| 11 | -9.039 | 0.5251 | air | patent surface 11 |
| 12 | 15.9619 | 5 | 1.4572 / 90.5 | patent surface 10 |
| 13 | -18.7 | 0.1694 | air | patent surface 9 |
| 14 | 26.4125 | 1 | 1.6166 / 44.3 | patent surface 8 |
| 15 | 8.7856 | 8.9 | 1.4350 / 94.8 | patent surface 7 |
| 16 | -7.717 | 1 | 1.5035 / 56.2 | patent surface 6 |
| 17 | -19.387 | 0.298 | air | patent surface 5 |
| 18 | 15.732 | 2 | 1.6969 / 56.0 | patent surface 4 |
| 19 | 64.4751 | 0.196 | air | patent surface 3 |
| 20 | 7.182 | 3.105 | 2.0304 / 28.8 | patent surface 2 |
| 21 | 16.6684 | 4.8285 | 1.4556 | patent surface 1 |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 4.8285 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- The text prints a largest working distance of 4.2 mm and a numerical aperture of 1.05. The
  paraxial focus lies at the printed distance of the specimen within 0.005 mm.

## Notes

- The table is for 3 immersion liquids, with one column of distances for each. Each has a folder of
  its own here.
- The patent prints no focal length. It is 6.482 mm; with the usual Zeiss tube lens of 164.5 mm this
  is a magnification of 25.4.
- The radius of patent surface 20 is printed as "U", which stands for a plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
