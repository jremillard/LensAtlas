# Catadioptric microscope objective, 12 elements, 4.0002 mm, NA 0.97

- lens: US7646533B2/table-1
- source: US7646533B2
- example: Table 1
- type: microscope objective
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.0002
- numerical_aperture: 0.97
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 12 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 4.0002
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.7604.
- Field: image heights up to 0.4.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.245 | 1.25 | 1.499683 | element 1, fused silica |
| 2 | 7.348 | 2 | air |  |
| 3 | 40.258 | 2 | 1.499683 | element 2, fused silica |
| 4 | -42.215 | 0.1 | air |  |
| 5 | 19.413 | 2.25 | 1.499683 | element 3, fused silica |
| 6 | -655.879 | 0.1 | air |  |
| 7 | 6.345 | 1.499 | 1.499683 | element 4, fused silica |
| 8 | 5.264 | 4.413 | air |  |
| 9 | -8.33 | 2.241 | 1.499683 | element 5, fused silica |
| 10 | -7.445 | 2 | air |  |
| 11 | 107.69 | 6.435 | 1.499683 | element 6, fused silica |
| 12 | -14.353 | 0.5 | air |  |
| 13 | -19.543 | 2 | 1.499683 | element 7, fused silica |
| 14 | -11.311 | 0.1 | air |  |
| 15 | -21.046 | 2 | 1.499683 | element 8, fused silica |
| 16 | -10.797 | 0.1 | air |  |
| 17 | 7.342 | 2.5 | 1.499683 | element 9, fused silica |
| 18 | -154.636 | 1.999 | air |  |
| 19 | infinity | 9.271 | air |  |
| 20 | -132.032 | 2.25 | 1.499683 | element 10, fused silica |
| 21 | -135.713 | 1.053 | air |  |
| 22 | 91.236 | 3.466 | 1.499683 | element 11, fused silica |
| 23 | infinity | -3.466 | mirror | element 11, fused silica |
| 24 | 91.236 | -1.053 | air |  |
| 25 | -135.713 | -2.25 | 1.499683 | element 10, fused silica |
| 26 | -132.032 | -9.271 | air |  |
| 27 | 19.013 | 9.271 | mirror | element 12 |
| 28 | -132.032 | 2.25 | 1.499683 | element 10, fused silica |
| 29 | -135.713 | 1.053 | air |  |
| 30 | 91.236 | 3.466 | 1.499683 | element 11, fused silica |
| 31 | infinity | 0.3 | air | to the specimen |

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
