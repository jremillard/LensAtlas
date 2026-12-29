# Catadioptric microscope objective, 22 elements, 8.5701 mm

- lens: US6801358B2/table-2
- source: US6801358B2
- example: Table 2
- type: microscope objective
- elements: 22
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.5701
- numerical_aperture: 0.7
- wavelength_um: 0.193304
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Corporation from the patent "Broad band deep
ultraviolet/vacuum ultraviolet catadioptric imaging system". It has 22 elements, mirrors and lenses
together. The light passes some lenses more than once, and every pass is a row of the table. The
focal length is 8.5701 mm (calculated, not printed).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 193.3 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: -32.204 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.998.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.014 | 3 | 1.560287 | element 1, fused silica |
| 2 | 25.381 | 74.761 | air |  |
| 3 | -29.809 | 5 | 1.560287 | element 2, fused silica |
| 4 | -31.309 | 1 | air |  |
| 5 | 183.355 | 7.5 | 1.560287 | element 3, fused silica |
| 6 | -109.361 | 0.5 | air |  |
| 7 | 99.287 | 7 | 1.560287 | element 4, fused silica |
| 8 | -250.439 | 1 | air |  |
| 9 | 50.01 | 5.5 | 1.560287 | element 5, fused silica |
| 10 | 118.693 | 3.882 | air |  |
| 11 | -216.754 | 4 | 1.560287 | element 6, fused silica |
| 12 | 127.307 | 44.956 | air |  |
| 13 | 28.389 | 24 | 1.560287 | element 7, fused silica |
| 14 | 7.676 | 0.683 | air |  |
| 15 | 12.387 | 3 | 1.501235 | element 8, CaF2 |
| 16 | -10.095 | 0.475 | air |  |
| 17 | -8.982 | 5.497 | 1.560287 | element 9, fused silica |
| 18 | 8 | 0.093 | air |  |
| 19 | 8.069 | 3 | 1.501235 | element 10, CaF2 |
| 20 | -9.002 | 5.673 | air |  |
| 21 | infinity | 0 | mirror | element 22 |
| 22 | infinity | -94.049 | air |  |
| 23 | 60.16 | -8 | 1.560287 | element 11, fused silica |
| 24 | 158.201 | -20.471 | air |  |
| 25 | 34.636 | -8 | 1.560287 | element 12, fused silica |
| 26 | 65.45 | 8 | mirror | element 12, fused silica |
| 27 | 34.636 | 20.471 | air |  |
| 28 | 158.201 | 8 | 1.560287 | element 11, fused silica |
| 29 | 60.16 | 94.049 | air |  |
| 30 | infinity | 0 | mirror | element 22 |
| 31 | infinity | -3.5 | air |  |
| 32 | infinity | -2.5 | air |  |
| 33 | -26.228 | -2.5 | 1.501235 | element 13, CaF2 |
| 34 | 12.608 | -0.102 | air |  |
| 35 | 12.417 | -9.995 | 1.560287 | element 14, fused silica |
| 36 | -34.27 | -2.11 | air |  |
| 37 | 70.277 | -2 | 1.501235 | element 15, CaF2 |
| 38 | 25.599 | -36.553 | air |  |
| 39 | -139.138 | -7 | 1.560287 | element 16, fused silica |
| 40 | 75.025 | -63.911 | air |  |
| 41 | -347.832 | -6 | 1.560287 | element 17, fused silica |
| 42 | -60.817 | -6 | air |  |
| 43 | -125.144 | -9 | 1.560287 | element 18, fused silica |
| 44 | 146.61 | -0.5 | air |  |
| 45 | -69.321 | -9 | 1.560287 | element 19, fused silica |
| 46 | 482.42 | -0.5 | air |  |
| 47 | -44.275 | -10.217 | 1.560287 | element 20, fused silica |
| 48 | -474.223 | -0.5 | air |  |
| 49 | -19.707 | -10.437 | 1.560287 | element 21, fused silica |
| 50 | -30.002 | -18.25 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 18.25 | mm | 0.073 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The first row of the patent's table, STO, is the stop. Its thickness is negative: the external
  pupil lies behind the vertex of the first lens. Surface 1 here is surface 2 there.
