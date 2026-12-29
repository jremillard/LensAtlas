# Microscope objective, 17 elements, 1.3333 mm, NA 0.9

- lens: US7019910B2/table-3
- source: US7019910B2
- example: Table 3
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3333
- numerical_aperture: 0.9
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Leica Microsystems Semiconductor GmbH from the patent "Inspection
microscope and objective for an inspection microscope". It has 17 elements with spherical surfaces
only. The focal length is 1.3333 mm, the numerical aperture on the side of the specimen 0.9. The
printed magnification is 150.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.3981.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.768 | 1.2 | 1.508551 | element 1, patent surface 34, quartz glass |
| 2 | -4.619 | 0.05 | air | patent surface 33 |
| 3 | -5.143 | 1 | 1.468033 | element 2, patent surface 32, CaF2 |
| 4 | 3.303 | 3.8 | air | patent surface 31 |
| 5 | -5.454 | 3.1 | 1.508551 | element 3, patent surface 30, quartz glass |
| 6 | 8.159 | 1.21 | air | patent surface 29 |
| 7 | -48.002 | 4.1 | 1.468033 | element 4, patent surface 28, CaF2 |
| 8 | -6.303 | 0.1 | air | patent surface 27 |
| 9 | -50.602 | 1.5 | 1.508551 | element 5, patent surface 26, quartz glass |
| 10 | 8.036 | 0.036 | air | patent surface 25 |
| 11 | 8.036 | 4.53 | 1.468033 | element 6, patent surface 24, CaF2 |
| 12 | -5.951 | 0.1 | air | patent surface 23 |
| 13 | -5.869 | 1.5 | 1.508551 | element 7, patent surface 22, quartz glass |
| 14 | -18.125 | 0.1 | air | patent surface 21 |
| 15 | 12.253 | 3.35 | 1.468033 | element 8, patent surface 20, CaF2 |
| 16 | -10 | 0.6 | air | patent surface 19 |
| 17 | -7.503 | 1.5 | 1.508551 | element 9, patent surface 18, quartz glass |
| 18 | 10.832 | 0.035 | air | patent surface 17 |
| 19 | 10.832 | 4.18 | 1.468033 | element 10, patent surface 16, CaF2 |
| 20 | -8.472 | 0.038 | air | patent surface 15 |
| 21 | -8.471 | 1.5 | 1.508551 | element 11, patent surface 14, quartz glass |
| 22 | 12.997 | 0.2 | air | patent surface 13 |
| 23 | 14.109 | 4.15 | 1.468033 | element 12, patent surface 12, CaF2 |
| 24 | -9.42 | 0.5 | air | patent surface 11 |
| 25 | 7.481 | 3.7 | 1.468033 | element 13, patent surface 10, CaF2 |
| 26 | -16.801 | 0.031 | air | patent surface 9 |
| 27 | -16.8 | 1.2 | 1.508551 | element 14, patent surface 8, quartz glass |
| 28 | 3.881 | 0.08 | air | patent surface 7 |
| 29 | 3.904 | 2.4 | 1.468033 | element 15, patent surface 6, CaF2 |
| 30 | 25.318 | 0.1 | air | patent surface 5 |
| 31 | 2.877 | 1.88 | 1.468033 | element 16, patent surface 4, CaF2 |
| 32 | 4.485 | 0.2 | air | patent surface 3 |
| 33 | 1.302 | 1.22 | 1.508551 | element 17, patent surface 2, quartz glass |
| 34 | 1.302 | 0.364 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.333333 | mm | 0.00533 | printed | printed magnification 150 with the tube lens of 200 mm |
| bf | paraxial focus from the last surface of the table |  | 0.364 | mm | 0.00146 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
