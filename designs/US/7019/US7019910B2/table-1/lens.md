# Microscope objective, 21 elements, 1.3333 mm, NA 0.9

- lens: US7019910B2/table-1
- source: US7019910B2
- example: Table 1
- type: microscope objective
- elements: 21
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
microscope and objective for an inspection microscope". It has 21 elements with spherical surfaces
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.3964.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.313 | 1.5 | 1.508551 | element 1, patent surface 42, quartz glass |
| 2 | -4.0356 | 0.05 | air | patent surface 41 |
| 3 | -10.6695 | 1 | 1.468033 | element 2, patent surface 40, CaF2 |
| 4 | 1.7127 | 5.5 | air | patent surface 39 |
| 5 | -30.3842 | 1 | 1.508551 | element 3, patent surface 38, quartz glass |
| 6 | 9.8514 | 0.05 | air | patent surface 37 |
| 7 | 7.192 | 2.8 | 1.468033 | element 4, patent surface 36, CaF2 |
| 8 | -4.0071 | 0.3 | air | patent surface 35 |
| 9 | -3.5732 | 1 | 1.508551 | element 5, patent surface 34, quartz glass |
| 10 | 27.4055 | 1.8 | air | patent surface 33 |
| 11 | -41.7404 | 3.5 | 1.468033 | element 6, patent surface 32, CaF2 |
| 12 | -7.0048 | 0.1 | air | patent surface 31 |
| 13 | -34.672 | 1.5 | 1.508551 | element 7, patent surface 30, quartz glass |
| 14 | 9.9195 | 0.02 | air | patent surface 29 |
| 15 | 9.9195 | 2.7 | 1.468033 | element 8, patent surface 28, CaF2 |
| 16 | -30.6023 | 0.3 | air | patent surface 27 |
| 17 | -2610.3417 | 1.5 | 1.508551 | element 9, patent surface 26, quartz glass |
| 18 | 12.6456 | 0.1 | air | patent surface 25 |
| 19 | 12.6456 | 3.4 | 1.468033 | element 10, patent surface 24, CaF2 |
| 20 | -11.6587 | 0.1 | air | patent surface 23 |
| 21 | -23.9793 | 1.5 | 1.508551 | element 11, patent surface 22, quartz glass |
| 22 | 9.2663 | 0.02 | air | patent surface 21 |
| 23 | 9.2663 | 2.9 | 1.468033 | element 12, patent surface 20, CaF2 |
| 24 | -23.172 | 0.1 | air | patent surface 19 |
| 25 | 58.9093 | 2.4 | 1.468033 | element 13, patent surface 18, CaF2 |
| 26 | -9.8492 | 0.02 | air | patent surface 17 |
| 27 | -9.8492 | 1.5 | 1.508551 | element 14, patent surface 16, quartz glass |
| 28 | 71.0504 | 0.2 | air | patent surface 15 |
| 29 | 15.0571 | 2.6 | 1.468033 | element 15, patent surface 14, CaF2 |
| 30 | -10.4603 | 0.02 | air | patent surface 13 |
| 31 | -10.4603 | 1.4 | 1.508551 | element 16, patent surface 12, quartz glass |
| 32 | 63.2383 | 0.5 | air | patent surface 11 |
| 33 | 6.3932 | 2.5 | 1.468033 | element 17, patent surface 10, CaF2 |
| 34 | -15.2835 | 0.02 | air | patent surface 9 |
| 35 | -15.2835 | 1.1 | 1.508551 | element 18, patent surface 8, quartz glass |
| 36 | 13.0257 | 0.1 | air | patent surface 7 |
| 37 | 3.3054 | 2.1 | 1.468033 | element 19, patent surface 6, CaF2 |
| 38 | -116.3432 | 0.02 | air | patent surface 5 |
| 39 | -116.3432 | 0.7 | 1.508551 | element 20, patent surface 4, quartz glass |
| 40 | 5.1142 | 0.2 | air | patent surface 3 |
| 41 | 1.007 | 1.02 | 1.508551 | element 21, patent surface 2, quartz glass |
| 42 | 1.007 | 0.418 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.333333 | mm | 0.00533 | printed | printed magnification 150 with the tube lens of 200 mm |
| bf | paraxial focus from the last surface of the table |  | 0.418 | mm | 0.00167 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 83 is printed as +13.0257. The lens works only with -13.0257, which also
  gives the printed intersection distance.
- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
