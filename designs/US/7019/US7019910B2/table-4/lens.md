# Microscope objective, 19 elements, 1.3333 mm, NA 0.9

- lens: US7019910B2/table-4
- source: US7019910B2
- example: Table 4
- type: microscope objective
- elements: 19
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
microscope and objective for an inspection microscope". It has 19 elements with spherical surfaces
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.3966.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.902 | 1.7 | 1.508551 | element 1, patent surface 38, quartz glass |
| 2 | -3.5153 | 0.05 | air | patent surface 37 |
| 3 | -5.0394 | 1 | 1.468033 | element 2, patent surface 36, CaF2 |
| 4 | 1.7885 | 5.8 | air | patent surface 35 |
| 5 | 35.5321 | 1 | 1.508551 | element 3, patent surface 34, quartz glass |
| 6 | 6.9364 | 0.05 | air | patent surface 33 |
| 7 | 6.0687 | 2.8 | 1.468033 | element 4, patent surface 32, CaF2 |
| 8 | -4.1771 | 0.3 | air | patent surface 31 |
| 9 | -3.787 | 1 | 1.508551 | element 5, patent surface 30, quartz glass |
| 10 | 11.6312 | 1.9 | air | patent surface 29 |
| 11 | -897.4094 | 4.7 | 1.468033 | element 6, patent surface 28, CaF2 |
| 12 | -6.904 | 0.1 | air | patent surface 27 |
| 13 | -93.5331 | 1.5 | 1.508551 | element 7, patent surface 26, quartz glass |
| 14 | 9.4168 | 0.02 | air | patent surface 25 |
| 15 | 9.4168 | 3.3 | 1.468033 | element 8, patent surface 24, CaF2 |
| 16 | -20.3658 | 0.2 | air | patent surface 23 |
| 17 | 140.7178 | 1.5 | 1.508551 | element 9, patent surface 22, quartz glass |
| 18 | 8.5251 | 0.02 | air | patent surface 21 |
| 19 | 8.5251 | 4.1 | 1.468033 | element 10, patent surface 20, CaF2 |
| 20 | -11.8848 | 0.2 | air | patent surface 19 |
| 21 | -15.6216 | 1.5 | 1.508551 | element 11, patent surface 18, quartz glass |
| 22 | 7.887 | 0.02 | air | patent surface 17 |
| 23 | 7.887 | 3 | 1.468033 | element 12, patent surface 16, CaF2 |
| 24 | -101.2944 | 0.2 | air | patent surface 15 |
| 25 | 12.9844 | 3 | 1.468033 | element 13, patent surface 14, CaF2 |
| 26 | -9.8461 | 0.02 | air | patent surface 13 |
| 27 | -9.8461 | 1.5 | 1.508551 | element 14, patent surface 12, quartz glass |
| 28 | 64.0972 | 0.4 | air | patent surface 11 |
| 29 | 6.828 | 2.8 | 1.468033 | element 15, patent surface 10, CaF2 |
| 30 | -12.1721 | 0.02 | air | patent surface 9 |
| 31 | -12.1721 | 1.2 | 1.508551 | element 16, patent surface 8, quartz glass |
| 32 | 10.7848 | 0.1 | air | patent surface 7 |
| 33 | 3.2531 | 2.2 | 1.468033 | element 17, patent surface 6, CaF2 |
| 34 | -27.0607 | 0.02 | air | patent surface 5 |
| 35 | -27.0607 | 0.7 | 1.508551 | element 18, patent surface 4, quartz glass |
| 36 | 5.4908 | 0.1 | air | patent surface 3 |
| 37 | 0.95 | 0.96 | 1.508551 | element 19, patent surface 2, quartz glass |
| 38 | 1.007 | 0.42 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.333333 | mm | 0.00533 | printed | printed magnification 150 with the tube lens of 200 mm |
| bf | paraxial focus from the last surface of the table |  | 0.42 | mm | 0.0051 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
