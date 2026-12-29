# Microscope objective, 16 elements, 3.1746 mm, NA 0.55

- lens: US7019910B2/table-2
- source: US7019910B2
- example: Table 2
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1746
- numerical_aperture: 0.55
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Leica Microsystems Semiconductor GmbH from the patent "Inspection
microscope and objective for an inspection microscope". It has 16 elements with spherical surfaces
only. The focal length is 3.1746 mm, the numerical aperture on the side of the specimen 0.55. The
printed magnification is 63.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 248 nm.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.5219.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.184 | 1.45 | 1.508551 | element 1, patent surface 32, quartz glass |
| 2 | -4.663 | 0.07 | air | patent surface 31 |
| 3 | -4.808 | 1.1 | 1.468033 | element 2, patent surface 30, CaF2 |
| 4 | 4.808 | 0.23 | air | patent surface 29 |
| 5 | 5.304 | 1.6 | 1.508551 | element 3, patent surface 28, quartz glass |
| 6 | 10.147 | 10.75 | air | patent surface 27 |
| 7 | infinity | 3.2 | 1.468033 | element 4, patent surface 26, CaF2 |
| 8 | -9.841 | 0.2 | air | patent surface 25 |
| 9 | -48.002 | 1.85 | 1.508551 | element 5, patent surface 24, quartz glass |
| 10 | 11.542 | 2.401 | air | patent surface 23 |
| 11 | infinity | 2 | 1.508551 | element 6, patent surface 22, quartz glass |
| 12 | 15.505 | 0.07 | air | patent surface 21 |
| 13 | 13.243 | 5.8 | 1.468033 | element 7, patent surface 20, CaF2 |
| 14 | -9.697 | 0.5 | air | patent surface 19 |
| 15 | -8.878 | 2 | 1.508551 | element 8, patent surface 18, quartz glass |
| 16 | 19.52 | 0.08 | air | patent surface 17 |
| 17 | 19.519 | 5 | 1.468033 | element 9, patent surface 16, CaF2 |
| 18 | -19.519 | 0.2 | air | patent surface 15 |
| 19 | 29.454 | 5.5 | 1.468033 | element 10, patent surface 14, CaF2 |
| 20 | -15.102 | 0.17 | air | patent surface 13 |
| 21 | -14.742 | 2 | 1.508551 | element 11, patent surface 12, quartz glass |
| 22 | 15.642 | 0.36 | air | patent surface 11 |
| 23 | 16.51 | 4.9 | 1.468033 | element 12, patent surface 10, CaF2 |
| 24 | -44.046 | 0.2 | air | patent surface 9 |
| 25 | 16.433 | 6.02 | 1.468033 | element 13, patent surface 8, CaF2 |
| 26 | -21.292 | 0.22 | air | patent surface 7 |
| 27 | -20.111 | 2 | 1.508551 | element 14, patent surface 6, quartz glass |
| 28 | 9.922 | 0.24 | air | patent surface 5 |
| 29 | 10.203 | 5.34 | 1.468033 | element 15, patent surface 4, CaF2 |
| 30 | -36.517 | 0.3 | air | patent surface 3 |
| 31 | 8.912 | 3.2 | 1.508551 | element 16, patent surface 2, quartz glass |
| 32 | 31.861 | 7.7 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.174603 | mm | 0.0127 | printed | printed magnification 63 with the tube lens of 200 mm |
| bf | paraxial focus from the last surface of the table |  | 7.7 | mm | 0.051 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- **Doubtful value** `f` (calculated 3.2017): The table itself gives 3.2017, 0.85% from the printed
  value. The magnification of 63 is a nominal value.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
