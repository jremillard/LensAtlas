# Microscope objective, 18 elements, 3.1746 mm, NA 0.9

- lens: US7019910B2/table-6
- source: US7019910B2
- example: Table 6
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1746
- numerical_aperture: 0.9
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Leica Microsystems Semiconductor GmbH from the patent "Inspection
microscope and objective for an inspection microscope". It has 18 elements with spherical surfaces
only. The focal length is 3.1746 mm, the numerical aperture on the side of the specimen 0.9. The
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.7454.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33 | 2.5 | 1.508551 | element 1, patent surface 36, quartz glass |
| 2 | -9.6434 | 0.1736 | air | patent surface 35 |
| 3 | -8.6117 | 1.3 | 1.468033 | element 2, patent surface 34, CaF2 |
| 4 | 13.4675 | 1.4 | air | patent surface 33 |
| 5 | -16.3383 | 2.8 | 1.468033 | element 3, patent surface 32, CaF2 |
| 6 | -8.1444 | 0.1 | air | patent surface 31 |
| 7 | -15.554 | 1.4 | 1.508551 | element 4, patent surface 30, quartz glass |
| 8 | 7.5117 | 3.848 | air | patent surface 29 |
| 9 | -356.43 | 1.9 | 1.508551 | element 5, patent surface 28, quartz glass |
| 10 | 15.4376 | 0.8 | air | patent surface 27 |
| 11 | 37.7818 | 3.3 | 1.468033 | element 6, patent surface 26, CaF2 |
| 12 | -21.6588 | 0.4 | air | patent surface 25 |
| 13 | 38.5138 | 5.3 | 1.468033 | element 7, patent surface 24, CaF2 |
| 14 | -9.3059 | 0.1088 | air | patent surface 23 |
| 15 | -9.2065 | 1.8 | 1.508551 | element 8, patent surface 22, quartz glass |
| 16 | 17.9557 | 0.4808 | air | patent surface 21 |
| 17 | 21.6045 | 5.8 | 1.468033 | element 9, patent surface 20, CaF2 |
| 18 | -14.5691 | 0.3 | air | patent surface 19 |
| 19 | 22.5022 | 5.75 | 1.468033 | element 10, patent surface 18, CaF2 |
| 20 | -15.3763 | 0.05 | air | patent surface 17 |
| 21 | -15.3763 | 1.8 | 1.508551 | element 11, patent surface 16, quartz glass |
| 22 | 16.2615 | 0.05 | air | patent surface 15 |
| 23 | 13.6015 | 6.5 | 1.468033 | element 12, patent surface 14, CaF2 |
| 24 | -16.4439 | 0.05 | air | patent surface 13 |
| 25 | -16.4439 | 1.8 | 1.508551 | element 13, patent surface 12, quartz glass |
| 26 | 11.0103 | 0.2968 | air | patent surface 11 |
| 27 | 11.6783 | 5.7 | 1.468033 | element 14, patent surface 10, CaF2 |
| 28 | -16.8037 | 0.3 | air | patent surface 9 |
| 29 | 8.1452 | 4.4 | 1.468033 | element 15, patent surface 8, CaF2 |
| 30 | -43.3114 | 0.3268 | air | patent surface 7 |
| 31 | -25.185 | 1.2 | 1.508551 | element 16, patent surface 6, quartz glass |
| 32 | 8.3322 | 0.2 | air | patent surface 5 |
| 33 | 3.243 | 2.5 | 1.468033 | element 17, patent surface 4, CaF2 |
| 34 | 4.6685 | 0.1 | air | patent surface 3 |
| 35 | 2.1486 | 1.72 | 1.508551 | element 18, patent surface 2, quartz glass |
| 36 | 2.1244 | 0.417 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.174603 | mm | 0.0127 | printed | printed magnification 63 with the tube lens of 200 mm |
| bf | paraxial focus from the last surface of the table |  | 0.417 | mm | 0.00167 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- **Doubtful value** `f` (calculated 3.1919): The table itself gives 3.1919, 0.55% from the printed
  value. The magnification of 63 is a nominal value.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
