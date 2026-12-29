# Microscope objective, 18 elements, 1.33 mm, NA 0.9

- lens: US7050223B1/table-3
- source: US7050223B1
- example: Table 3
- type: microscope objective
- elements: 18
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
microscope objective with parfocal IR focus". It has 18 elements with spherical surfaces only. The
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
| 1 | 9.3744 | 1.7 | 1.508551 | element 1, patent surface 27, quartz glass |
| 2 | -3.095 | 1.01 | 1.468033 | element 2, patent surface 26, CaF2 |
| 3 | 3.4258 | 8 | air | patent surface 25 |
| 4 | -8.5312 | 1 | 1.508551 | element 3, patent surface 24, quartz glass |
| 5 | 3.8598 | 2.32 | 1.468033 | element 4, patent surface 23, CaF2 |
| 6 | -2.8129 | 1 | 1.508551 | element 5, patent surface 22, quartz glass |
| 7 | 6.0761 | 2.1332 | air | patent surface 21 |
| 8 | -70.4961 | 1.5 | 1.508551 | element 6, patent surface 20, quartz glass |
| 9 | 12.5815 | 2.5 | 1.468033 | element 7, patent surface 19, CaF2 |
| 10 | -12.4177 | 0.2 | air | patent surface 18 |
| 11 | 36.7659 | 2.5 | 1.468033 | element 8, patent surface 17, CaF2 |
| 12 | -9.4897 | 0.1 | air | patent surface 16 |
| 13 | -97.3172 | 1.5 | 1.508551 | element 9, patent surface 15, quartz glass |
| 14 | 8.8498 | 4.52 | 1.468033 | element 10, patent surface 14, CaF2 |
| 15 | -8.4487 | 1.5 | 1.508551 | element 11, patent surface 13, quartz glass |
| 16 | -45.5404 | 0.2 | air | patent surface 12 |
| 17 | 13.2977 | 3.91 | 1.468033 | element 12, patent surface 11, CaF2 |
| 18 | -11.0395 | 1.5 | 1.508551 | element 13, patent surface 10, quartz glass |
| 19 | 6.0823 | 4.01 | 1.468033 | element 14, patent surface 9, CaF2 |
| 20 | -18.3192 | 0.4 | air | patent surface 8 |
| 21 | 5.7651 | 4.01 | 1.468033 | element 15, patent surface 7, CaF2 |
| 22 | -7.1597 | 1.2 | 1.508551 | element 16, patent surface 6, quartz glass |
| 23 | 4.1758 | 0.1 | air | patent surface 5 |
| 24 | 2.5872 | 1.783 | 1.468033 | element 17, patent surface 4, CaF2 |
| 25 | 12.0535 | 0.1 | air | patent surface 3 |
| 26 | 1.0795 | 1.0168 | 1.508551 | element 18, patent surface 2, quartz glass |
| 27 | 1.0391 | 0.3978 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.00532 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.3978 | mm | 0.00159 | printed | printed distance to the specimen |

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
