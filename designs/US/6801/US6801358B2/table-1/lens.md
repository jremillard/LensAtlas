# Catadioptric microscope objective, 18 elements, 8.5293 mm

- lens: US6801358B2/table-1
- source: US6801358B2
- example: Table 1
- type: microscope objective
- elements: 18
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.5293
- numerical_aperture: 0.7
- wavelength_um: 0.193304
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Corporation from the patent "Broad band deep
ultraviolet/vacuum ultraviolet catadioptric imaging system". It has 18 elements, mirrors and lenses
together. The light passes some lenses more than once, and every pass is a row of the table. The
focal length is 8.5293 mm (calculated, not printed).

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
- Stop: -32.038 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.941.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.983 | 5 | 1.560287 | element 1, fused silica |
| 2 | 18.305 | 4.216 | air |  |
| 3 | -27.049 | 5 | 1.560287 | element 2, fused silica |
| 4 | -61.738 | 33.261 | air |  |
| 5 | 1276.054 | 7 | 1.560287 | element 3, fused silica |
| 6 | -83.831 | 0.5 | air |  |
| 7 | 79.482 | 8 | 1.560287 | element 4, fused silica |
| 8 | -229.25 | 1 | air |  |
| 9 | 47.191 | 7 | 1.560287 | element 5, fused silica |
| 10 | 138.08 | 66.471 | air |  |
| 11 | 14.544 | 4 | 1.560287 | element 6, fused silica |
| 12 | 514.189 | 7.697 | air |  |
| 13 | infinity | 0 | mirror | element 18 |
| 14 | infinity | -77.947 | air |  |
| 15 | 50.786 | -8 | 1.560287 | element 7, fused silica |
| 16 | 139.802 | -22.299 | air |  |
| 17 | 32.934 | -8 | 1.560287 | element 8, fused silica |
| 18 | 60.774 | 8 | mirror | element 8, fused silica |
| 19 | 32.934 | 22.299 | air |  |
| 20 | 139.802 | 8 | 1.560287 | element 7, fused silica |
| 21 | 50.786 | 77.947 | air |  |
| 22 | infinity | 0 | mirror | element 18 |
| 23 | infinity | -3.5 | air |  |
| 24 | infinity | -2.5 | air |  |
| 25 | -50.929 | -5.724 | 1.560287 | element 9, fused silica |
| 26 | -41.159 | -1.814 | air |  |
| 27 | 302.166 | -6 | 1.560287 | element 10, fused silica |
| 28 | 24.557 | -48.713 | air |  |
| 29 | 544.674 | -6.5 | 1.560287 | element 11, fused silica |
| 30 | 89.379 | -30.822 | air |  |
| 31 | -90.727 | -12.569 | 1.560287 | element 12, fused silica |
| 32 | -64.505 | -6 | air |  |
| 33 | -233.637 | -8 | 1.560287 | element 13, fused silica |
| 34 | 83.534 | -0.5 | air |  |
| 35 | -92.578 | -5.679 | 1.560287 | element 14, fused silica |
| 36 | 1208.052 | -0.5 | air |  |
| 37 | -50.386 | -5.8316 | 1.560287 | element 15, fused silica |
| 38 | -146.956 | -0.5 | air |  |
| 39 | -30.274 | -5.971 | 1.560287 | element 16, fused silica |
| 40 | -56.351 | -0.5 | air |  |
| 41 | -12.744 | -7.155 | 1.560287 | element 17, fused silica |
| 42 | -12.195 | -14.453 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 14.453 | mm | 0.0578 | printed | printed distance to the specimen |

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
