# Catadioptric microscope objective, 17 elements, 10.719 mm

- lens: US6801358B2/table-5
- source: US6801358B2
- example: Table 5
- type: microscope objective
- elements: 17
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.719
- numerical_aperture: 0.7
- wavelength_um: 0.193304
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Corporation from the patent "Broad band deep
ultraviolet/vacuum ultraviolet catadioptric imaging system". It has 17 elements, mirrors and lenses
together. The light passes some lenses more than once, and every pass is a row of the table. The
focal length is 10.719 mm (calculated, not printed).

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
- Stop: 35.063 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.007.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 527.763 | 4 | 1.560287 | element 1, fused silica |
| 2 | -32.542 | 8.204 | air |  |
| 3 | 572.044 | 2 | 1.560287 | element 2, fused silica |
| 4 | 16.118 | 1.447 | air |  |
| 5 | 17.545 | 5 | 1.501235 | element 3, CaF2 |
| 6 | -65.29 | 35.838 | air |  |
| 7 | infinity | 0 | mirror | element 17 |
| 8 | infinity | -96.873 | air |  |
| 9 | -795.11 | -10 | 1.560287 | element 4, fused silica |
| 10 | 92.663 | -199.957 | air |  |
| 11 | 64.768 | -8 | 1.560287 | element 5, fused silica |
| 12 | 281.874 | -14.019 | air |  |
| 13 | 38.871 | -9 | 1.560287 | element 6, fused silica |
| 14 | 80.841 | 9 | mirror | element 6, fused silica |
| 15 | 38.871 | 14.019 | air |  |
| 16 | 281.874 | 8 | 1.560287 | element 5, fused silica |
| 17 | 64.768 | 199.957 | air |  |
| 18 | 92.663 | 10 | 1.560287 | element 4, fused silica |
| 19 | -795.11 | 96.873 | air |  |
| 20 | infinity | 9.399 | air |  |
| 21 | -16.045 | 2 | 1.560287 | element 7, fused silica |
| 22 | 24.034 | 0.217 | air |  |
| 23 | 24.751 | 4 | 1.501235 | element 8, CaF2 |
| 24 | -16.515 | 22.166 | air |  |
| 25 | 38.99 | 4 | 1.560287 | element 9, fused silica |
| 26 | 41.231 | 164.091 | air |  |
| 27 | 1232.004 | 10 | 1.560287 | element 10, fused silica |
| 28 | -95.859 | 1 | air |  |
| 29 | 79.148 | 9 | 1.560287 | element 11, fused silica |
| 30 | -1367.718 | 33.541 | air |  |
| 31 | -59.58 | 4 | 1.560287 | element 12, fused silica |
| 32 | 201.391 | 45.68 | air |  |
| 33 | 173.228 | 4.5 | 1.560287 | element 13, fused silica |
| 34 | 58.668 | 7.5 | air |  |
| 35 | -127.932 | 6 | 1.560287 | element 14, fused silica |
| 36 | -41.246 | 1 | air |  |
| 37 | 31.082 | 9 | 1.560287 | element 15, fused silica |
| 38 | 153.068 | 1 | air |  |
| 39 | 17.627 | 12.491 | 1.560287 | element 16, fused silica |
| 40 | 35.39 | 11.566 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 11.566 | mm | 0.0463 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The first row of the patent's table, STO, is the stop. Surface 1 here is surface 2 there.
