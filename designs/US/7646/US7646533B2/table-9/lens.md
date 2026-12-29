# Catadioptric microscope objective, 12 elements, 12.002 mm, NA 0.97

- lens: US7646533B2/table-9
- source: US7646533B2
- example: Table 9
- type: microscope objective
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.002
- numerical_aperture: 0.97
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 12 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 12.002
mm (calculated, not printed), the numerical aperture on the side of the specimen 0.97.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 266 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 23.284.
- Field: image heights up to 1.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.274 | 3.75 | 1.499683 | element 1, fused silica |
| 2 | 21.831 | 6 | air |  |
| 3 | 201.419 | 6 | 1.499683 | element 2, fused silica |
| 4 | -95.809 | 0.3 | air |  |
| 5 | 57.148 | 6.75 | 1.499683 | element 3, fused silica |
| 6 | -459.787 | 0.3 | air |  |
| 7 | 27.916 | 4 | 1.499683 | element 4, fused silica |
| 8 | 22.298 | 11.408 | air |  |
| 9 | -21.925 | 5 | 1.499683 | element 5, fused silica |
| 10 | -21.671 | 17.531 | air |  |
| 11 | -63.955 | 6 | 1.499683 | element 6, fused silica |
| 12 | -31.122 | 0.1 | air |  |
| 13 | infinity | 0 | air |  |
| 14 | 150.035 | 6 | 1.499683 | element 7, fused silica |
| 15 | -53.788 | 2.965 | air |  |
| 16 | -29.055 | 5 | 1.499683 | element 8, fused silica |
| 17 | -26.898 | 9.384 | air |  |
| 18 | 24.585 | 6 | 1.499683 | element 9, fused silica |
| 19 | -80.461 | 5.999 | air |  |
| 20 | infinity | 30.59 | air |  |
| 21 | -424.22 | 6 | 1.499683 | element 10, fused silica |
| 22 | -401.074 | 4.086 | air |  |
| 23 | 325.485 | 14.718 | 1.499683 | element 11, fused silica |
| 24 | infinity | -14.718 | mirror | element 11, fused silica |
| 25 | 325.485 | -4.086 | air |  |
| 26 | -401.074 | -6 | 1.499683 | element 10, fused silica |
| 27 | -424.22 | -30.59 | air |  |
| 28 | 64.605 | 30.59 | mirror | element 12 |
| 29 | -424.22 | 6 | 1.499683 | element 10, fused silica |
| 30 | -401.074 | 4.086 | air |  |
| 31 | 325.485 | 14.718 | 1.499683 | element 11, fused silica |
| 32 | infinity | 0.3 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.02 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The patent gives a field of about 2.0 mm diameter on the specimen.
- The patent says that there is an aperture stop, and that its figure does not show it.
