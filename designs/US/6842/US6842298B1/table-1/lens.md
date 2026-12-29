# Catadioptric microscope objective, 12 elements, 9.3753 mm, NA 0.8

- lens: US6842298B1/table-1
- source: US6842298B1
- example: Table 1
- type: microscope objective
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.3753
- numerical_aperture: 0.8
- wavelength_um: 0.193304
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Broad
band DUV, VUV long-working distance catadioptric imaging system". It has 12 elements, mirrors and
lenses together. The light passes some lenses more than once, and every pass is a row of the table.
The focal length is 9.3753 mm (calculated, not printed), the numerical aperture on the side of the
specimen 0.8.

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
- Stop: 15.188841 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.001.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -81.627908 | 3.5 | 1.560287 | element 1, fused silica |
| 2 | -18.040685 | 22.449116 | air |  |
| 3 | 18.74457 | 2 | 1.560287 | element 2, fused silica |
| 4 | 795.137592 | 1.998104 | air |  |
| 5 | 84.996662 | 5 | 1.560287 | element 3, fused silica |
| 6 | 40.302422 | 97.532362 | air |  |
| 7 | -78.567476 | 5 | 1.560287 | element 4, fused silica |
| 8 | -132.110046 | -5 | mirror | element 4, fused silica |
| 9 | -78.567476 | -97.532362 | air |  |
| 10 | 40.302422 | -5 | 1.560287 | element 3, fused silica |
| 11 | 84.996662 | 5 | mirror | element 3, fused silica |
| 12 | 40.302422 | 97.532362 | air |  |
| 13 | -78.567476 | 5 | 1.560287 | element 4, fused silica |
| 14 | -132.110046 | 14.180612 | air |  |
| 15 | 41.906043 | 2.999944 | 1.560287 | element 5, fused silica |
| 16 | -19.645329 | 0.499948 | air |  |
| 17 | 10.206534 | 6.643053 | 1.560287 | element 6, fused silica |
| 18 | 6.314274 | 5.385248 | air |  |
| 19 | -6.571777 | 8.442713 | 1.560287 | element 7, fused silica |
| 20 | -11.608676 | 19.085531 | air |  |
| 21 | 29.380754 | 2.999908 | 1.560287 | element 8, fused silica |
| 22 | 25.288697 | 4.186877 | air |  |
| 23 | 55.554188 | 6.84081 | 1.560287 | element 9, fused silica |
| 24 | -51.735654 | 0.5 | air |  |
| 25 | 53.425082 | 5.141563 | 1.560287 | element 10, fused silica |
| 26 | -275.827116 | 0.5 | air |  |
| 27 | 27.209707 | 5.295973 | 1.560287 | element 11, fused silica |
| 28 | 85.400041 | 0.5 | air |  |
| 29 | 13.757522 | 6.782701 | 1.560287 | element 12, fused silica |
| 30 | 69.464423 | 8.236734 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 8.236734 | mm | 0.0329 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The first row of the patent's table, STO, is the stop. Surface 1 here is surface 2 there.
