# Microscope objective, 20 elements, 1 mm, NA 0.9

- lens: US7019910B2/table-5
- source: US7019910B2
- example: Table 5
- type: microscope objective
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.9
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Leica Microsystems Semiconductor GmbH from the patent "Inspection
microscope and objective for an inspection microscope". It has 20 elements with spherical surfaces
only. The focal length is 1 mm, the numerical aperture on the side of the specimen 0.9. The printed
magnification is 200.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.799.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33 | 1.7 | 1.508551 | element 1, patent surface 40, quartz glass |
| 2 | -7.5116 | 0.1993 | air | patent surface 39 |
| 3 | -6.1983 | 1 | 1.468033 | element 2, patent surface 38, CaF2 |
| 4 | 3.7004 | 0.05 | air | patent surface 37 |
| 5 | 3.0606 | 1.5 | 1.508551 | element 3, patent surface 36, quartz glass |
| 6 | 3.663 | 9 | air | patent surface 35 |
| 7 | -6.8053 | 1 | 1.508551 | element 4, patent surface 34, quartz glass |
| 8 | 12.1375 | 0.1151 | air | patent surface 33 |
| 9 | 14.6005 | 2 | 1.468033 | element 5, patent surface 32, CaF2 |
| 10 | -6.8762 | 0.05 | air | patent surface 31 |
| 11 | -7.368 | 1 | 1.508551 | element 6, patent surface 30, quartz glass |
| 12 | 6.2817 | 1.8263 | air | patent surface 29 |
| 13 | 62.2415 | 3.8 | 1.468033 | element 7, patent surface 28, CaF2 |
| 14 | -11.5539 | 0.1 | air | patent surface 27 |
| 15 | -92.3864 | 1.5 | 1.508551 | element 8, patent surface 26, quartz glass |
| 16 | 9.7847 | 0.05 | air | patent surface 25 |
| 17 | 9.7847 | 4.2788 | 1.468033 | element 9, patent surface 24, CaF2 |
| 18 | -6.1198 | 0.05 | air | patent surface 23 |
| 19 | -6.1198 | 1.5 | 1.508551 | element 10, patent surface 22, quartz glass |
| 20 | -11.9103 | 0.1 | air | patent surface 21 |
| 21 | 12.9233 | 3.4593 | 1.468033 | element 11, patent surface 20, CaF2 |
| 22 | -10.8133 | 0.5016 | air | patent surface 19 |
| 23 | -8.4705 | 1.5 | 1.508551 | element 12, patent surface 18, quartz glass |
| 24 | 10.1508 | 0.05 | air | patent surface 17 |
| 25 | 10.1508 | 4.0274 | 1.468033 | element 13, patent surface 16, CaF2 |
| 26 | -9.4708 | 0.05 | air | patent surface 15 |
| 27 | -9.4708 | 1.5 | 1.508551 | element 14, patent surface 14, quartz glass |
| 28 | 10.9741 | 0.157 | air | patent surface 13 |
| 29 | 11.5633 | 4.3403 | 1.468033 | element 15, patent surface 12, CaF2 |
| 30 | -9.9453 | 0.5 | air | patent surface 11 |
| 31 | 8.9154 | 3.3201 | 1.468033 | element 16, patent surface 10, CaF2 |
| 32 | -15.241 | 0.05 | air | patent surface 9 |
| 33 | -15.241 | 1.2 | 1.508551 | element 17, patent surface 8, quartz glass |
| 34 | 4.2122 | 0.05 | air | patent surface 7 |
| 35 | 4.1705 | 2.2 | 1.468033 | element 18, patent surface 6, CaF2 |
| 36 | 19.1192 | 0.1 | air | patent surface 5 |
| 37 | 3.0395 | 2 | 1.468033 | element 19, patent surface 4, CaF2 |
| 38 | 4.6344 | 0.2 | air | patent surface 3 |
| 39 | 1.2832 | 1.3417 | 1.508551 | element 20, patent surface 2, quartz glass |
| 40 | 1.3406 | 0.384 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | printed magnification 200 with the tube lens of 200 mm |

## Printed but not compared

- Distance of 0.384 after the last surface: the paraxial focus is at 0.38174. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
