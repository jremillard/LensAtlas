# Microscope objective, 16 elements, 1.33 mm, NA 0.9

- lens: US7050223B1/table-2
- source: US7050223B1
- example: Table 2
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- numerical_aperture: 0.9
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Leica Microsystems Semiconductor GmbH from the patent "DUV-capable
microscope objective with parfocal IR focus". It has 16 elements with spherical surfaces only. The
focal length is 1.33 mm, the numerical aperture on the side of the specimen 0.9. The printed
magnification is 150.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.4.
- Field: image heights up to 0.03667.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.6344 | 1 | 1.468033 | element 1, patent surface 24, CaF2 |
| 2 | 2.76 | 1.8 | 1.508551 | element 2, patent surface 23, quartz glass |
| 3 | -16.0258 | 8.7871 | air | patent surface 22 |
| 4 | -15.8712 | 1 | 1.508551 | element 3, patent surface 21, quartz glass |
| 5 | 6.5982 | 2.3 | 1.468033 | element 4, patent surface 20, CaF2 |
| 6 | -3.2133 | 1 | 1.508551 | element 5, patent surface 19, quartz glass |
| 7 | 4.8385 | 2.5134 | air | patent surface 18 |
| 8 | 13.7614 | 5 | 1.468033 | element 6, patent surface 17, CaF2 |
| 9 | -8.6308 | 0.3 | air | patent surface 16 |
| 10 | -53.0171 | 1.5 | 1.508551 | element 7, patent surface 15, quartz glass |
| 11 | 7.1436 | 4.5 | 1.468033 | element 8, patent surface 14, CaF2 |
| 12 | -5.9362 | 1.5 | 1.508551 | element 9, patent surface 13, quartz glass |
| 13 | -28.4123 | 0.3 | air | patent surface 12 |
| 14 | 11.1917 | 3.5 | 1.468033 | element 10, patent surface 11, CaF2 |
| 15 | -7.8911 | 1.5 | 1.508551 | element 11, patent surface 10, quartz glass |
| 16 | 5.4344 | 3.9 | 1.468033 | element 12, patent surface 9, CaF2 |
| 17 | -19.0418 | 0.3 | air | patent surface 8 |
| 18 | 5.4508 | 4 | 1.468033 | element 13, patent surface 7, CaF2 |
| 19 | -6.4887 | 1.2 | 1.508551 | element 14, patent surface 6, quartz glass |
| 20 | 5.499 | 0.13 | air | patent surface 5 |
| 21 | 2.5295 | 1.7655 | 1.468033 | element 15, patent surface 4, CaF2 |
| 22 | 13.2322 | 0.1 | air | patent surface 3 |
| 23 | 0.922 | 0.82 | 1.508551 | element 16, patent surface 2, quartz glass |
| 24 | 0.798 | 0.4715 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.00532 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.4715 | mm | 0.00189 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 150: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent prints a field number of 11 and a magnification of 150.
