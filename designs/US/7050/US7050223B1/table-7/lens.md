# Microscope objective, 18 elements, 1.33 mm, NA 0.9

- lens: US7050223B1/table-7
- source: US7050223B1
- example: Table 7
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- numerical_aperture: 0.9
- wavelength_um: 0.266
- reading: AI

## Description

A microscope objective by Leica Microsystems Semiconductor GmbH from the patent "DUV-capable
microscope objective with parfocal IR focus". It has 18 elements with spherical surfaces only. The
focal length is 1.33 mm, the numerical aperture on the side of the specimen 0.9. The printed
magnification is 150.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 266 nm.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.4001.
- Field: image heights up to 0.03667.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.4479 | 1.7 | 1.499683 | element 1, patent surface 27, quartz glass |
| 2 | -3.4871 | 1.01 | 1.462093 | element 2, patent surface 26, CaF2 |
| 3 | 4.5195 | 7.3016 | air | patent surface 25 |
| 4 | -14.9886 | 1 | 1.499683 | element 3, patent surface 24, quartz glass |
| 5 | 5.397 | 2.32 | 1.462093 | element 4, patent surface 23, CaF2 |
| 6 | -3.5393 | 1 | 1.499683 | element 5, patent surface 22, quartz glass |
| 7 | 6.0019 | 1.5628 | air | patent surface 21 |
| 8 | 767.1858 | 2.2117 | 1.499683 | element 6, patent surface 20, quartz glass |
| 9 | 14.2067 | 3 | 1.462093 | element 7, patent surface 19, CaF2 |
| 10 | -13.2319 | 0.2 | air | patent surface 18 |
| 11 | 29.6393 | 2.5 | 1.462093 | element 8, patent surface 17, CaF2 |
| 12 | -10.6335 | 0.1 | air | patent surface 16 |
| 13 | -54.4105 | 1.5 | 1.499683 | element 9, patent surface 15, quartz glass |
| 14 | 8.6827 | 4.52 | 1.462093 | element 10, patent surface 14, CaF2 |
| 15 | -9.6857 | 1.5 | 1.499683 | element 11, patent surface 13, quartz glass |
| 16 | -48.8685 | 0.2 | air | patent surface 12 |
| 17 | 13.1275 | 3.91 | 1.462093 | element 12, patent surface 11, CaF2 |
| 18 | -9.6704 | 1.5 | 1.499683 | element 13, patent surface 10, quartz glass |
| 19 | 5.8544 | 4.01 | 1.462093 | element 14, patent surface 9, CaF2 |
| 20 | -17.398 | 0.4 | air | patent surface 8 |
| 21 | 5.5472 | 4.01 | 1.462093 | element 15, patent surface 7, CaF2 |
| 22 | -7.1241 | 1.2 | 1.499683 | element 16, patent surface 6, quartz glass |
| 23 | 3.5785 | 0.1 | air | patent surface 5 |
| 24 | 2.4758 | 1.6752 | 1.462093 | element 17, patent surface 4, CaF2 |
| 25 | 13.2444 | 0.1 | air | patent surface 3 |
| 26 | 1.0164 | 0.9862 | 1.499683 | element 18, patent surface 2, quartz glass |
| 27 | 1.0196 | 0.3913 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.00532 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.3913 | mm | 0.00157 | printed | printed distance to the specimen |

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
