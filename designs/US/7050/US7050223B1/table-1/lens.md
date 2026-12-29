# Microscope objective, 16 elements, 1.6 mm, NA 0.9

- lens: US7050223B1/table-1
- source: US7050223B1
- example: Table 1
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- numerical_aperture: 0.9
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Leica Microsystems Semiconductor GmbH from the patent "DUV-capable
microscope objective with parfocal IR focus". It has 16 elements with spherical surfaces only. The
focal length is 1.6 mm, the numerical aperture on the side of the specimen 0.9. The printed
magnification is 125.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.88.
- Field: image heights up to 0.044.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.7442 | 1 | 1.468033 | element 1, patent surface 24, CaF2 |
| 2 | 3.9748 | 1.8 | 1.508551 | element 2, patent surface 23, quartz glass |
| 3 | -35.5703 | 10.5044 | air | patent surface 22 |
| 4 | -17.1649 | 1.8 | 1.468033 | element 3, patent surface 21, CaF2 |
| 5 | -4.9685 | 1 | 1.508551 | element 4, patent surface 20, quartz glass |
| 6 | 4.5852 | 2.4491 | air | patent surface 19 |
| 7 | 15.3526 | 1.5 | 1.508551 | element 5, patent surface 18, quartz glass |
| 8 | 7.9818 | 3.6991 | 1.468033 | element 6, patent surface 17, CaF2 |
| 9 | -8.0439 | 0.5 | air | patent surface 16 |
| 10 | -46.0867 | 1.5 | 1.508551 | element 7, patent surface 15, quartz glass |
| 11 | 5.5509 | 4.7 | 1.468033 | element 8, patent surface 14, CaF2 |
| 12 | -6.9453 | 1.5 | 1.508551 | element 9, patent surface 13, quartz glass |
| 13 | -55.5878 | 0.3 | air | patent surface 12 |
| 14 | 9.8177 | 3.3 | 1.468033 | element 10, patent surface 11, CaF2 |
| 15 | -6.5944 | 1.5 | 1.508551 | element 11, patent surface 10, quartz glass |
| 16 | 5.2007 | 3 | 1.468033 | element 12, patent surface 9, CaF2 |
| 17 | -23.3873 | 0.3 | air | patent surface 8 |
| 18 | 5.4651 | 4 | 1.468033 | element 13, patent surface 7, CaF2 |
| 19 | -6.6947 | 1.2 | 1.508551 | element 14, patent surface 6, quartz glass |
| 20 | 8.4514 | 0.15 | air | patent surface 5 |
| 21 | 2.6823 | 1.779 | 1.468033 | element 15, patent surface 4, CaF2 |
| 22 | 14.1404 | 0.1 | air | patent surface 3 |
| 23 | 0.9149 | 0.8568 | 1.508551 | element 16, patent surface 2, quartz glass |
| 24 | 0.7759 | 0.4424 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.4424 | mm | 0.00177 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 125: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent prints a field number of 11 and a magnification of 125.
