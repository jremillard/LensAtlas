# Catadioptric microscope objective, 12 elements, 4.0008 mm, NA 0.97

- lens: US7646533B2/table-10
- source: US7646533B2
- example: Table 10
- type: microscope objective
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.0008
- numerical_aperture: 0.97
- wavelength_um: 0.213
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 12 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 4.0008
mm (calculated, not printed), the numerical aperture on the side of the specimen 0.97.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 213 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.7616.
- Field: image heights up to 0.4.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.471 | 1.25 | 1.53518 | element 1, fused silica |
| 2 | 7.395 | 2 | air |  |
| 3 | 39.732 | 2 | 1.53518 | element 2, fused silica |
| 4 | -52.562 | 0.1 | air |  |
| 5 | 17.947 | 2.25 | 1.53518 | element 3, fused silica |
| 6 | 8869.5 | 0.1 | air |  |
| 7 | 6.686 | 1.5 | 1.53518 | element 4, fused silica |
| 8 | 5.427 | 4.362 | air |  |
| 9 | -9.58 | 2.001 | 1.53518 | element 5, fused silica |
| 10 | -7.651 | 4.474 | air |  |
| 11 | -23.309 | 2 | 1.53518 | element 6, fused silica |
| 12 | -10.088 | 0.566 | air |  |
| 13 | -18.544 | 2 | 1.53518 | element 7, fused silica |
| 14 | -10.746 | 0.1 | air |  |
| 15 | -14.286 | 2 | 1.53518 | element 8, fused silica |
| 16 | -9.423 | 0.1 | air |  |
| 17 | 7.162 | 2.5 | 1.53518 | element 9, fused silica |
| 18 | 261.022 | 1.999 | air |  |
| 19 | infinity | 9.522 | air |  |
| 20 | -141.985 | 2.253 | 1.53518 | element 10, fused silica |
| 21 | -141.433 | 1.364 | air |  |
| 22 | 106.906 | 3.872 | 1.53518 | element 11, fused silica |
| 23 | infinity | -3.872 | mirror | element 11, fused silica |
| 24 | 106.906 | -1.364 | air |  |
| 25 | -141.433 | -2.253 | 1.53518 | element 10, fused silica |
| 26 | -141.985 | -9.522 | air |  |
| 27 | 19.985 | 9.522 | mirror | element 12 |
| 28 | -141.985 | 2.253 | 1.53518 | element 10, fused silica |
| 29 | -141.433 | 1.364 | air |  |
| 30 | 106.906 | 3.872 | 1.53518 | element 11, fused silica |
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
