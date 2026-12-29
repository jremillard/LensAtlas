# Catadioptric microscope objective, 12 elements, 3.9999 mm, NA 0.97

- lens: US7646533B2/table-3
- source: US7646533B2
- example: Table 3
- type: microscope objective
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9999
- numerical_aperture: 0.97
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 12 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 3.9999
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.7599.
- Field: image heights up to 0.4.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.572 | 2.5 | 1.499683 | element 1, fused silica |
| 2 | -42.996 | 0.1 | air |  |
| 3 | 22.702 | 1.25 | 1.499683 | element 2, fused silica |
| 4 | 6.601 | 2.5 | air |  |
| 5 | 22.179 | 1.25 | 1.499683 | element 3, fused silica |
| 6 | 9.777 | 4.529 | air |  |
| 7 | 12.902 | 3 | 1.499683 | element 4, fused silica |
| 8 | -166.609 | 0.1 | air |  |
| 9 | 9.209 | 2.75 | 1.499683 | element 5, fused silica |
| 10 | 19.323 | 0.1 | air |  |
| 11 | 6.418 | 3 | 1.499683 | element 6, fused silica |
| 12 | 9.66 | 1.095 | air |  |
| 13 | 9.92 | 1.249 | 1.499683 | element 7, fused silica |
| 14 | 3.831 | 4.074 | air |  |
| 15 | 9.999 | 3.464 | 1.499683 | element 8, fused silica |
| 16 | -5.505 | 0.1 | air |  |
| 17 | 6.407 | 2 | 1.499683 | element 9, fused silica |
| 18 | 130.998 | 2 | air |  |
| 19 | infinity | 1.903 | air |  |
| 20 | infinity | 6.651 | air |  |
| 21 | 1145.4 | 1.5 | 1.499683 | element 10, fused silica |
| 22 | 41.017 | 1.657 | air |  |
| 23 | 28.492 | 3.353 | 1.499683 | element 11, fused silica |
| 24 | infinity | -3.353 | mirror | element 11, fused silica |
| 25 | 28.492 | -1.657 | air |  |
| 26 | 41.017 | -1.5 | 1.499683 | element 10, fused silica |
| 27 | 1145.4 | -6.651 | air |  |
| 28 | 16.492 | 6.651 | mirror | element 12 |
| 29 | 1145.4 | 1.5 | 1.499683 | element 10, fused silica |
| 30 | 41.017 | 1.657 | air |  |
| 31 | 28.492 | 3.353 | 1.499683 | element 11, fused silica |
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
- The patent gives a field of about 0.8 mm diameter on the specimen.
- The patent says that there is an aperture stop, and that its figure does not show it.
