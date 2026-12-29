# Tube lens, 4 elements, 200 mm

- lens: US7050223B1/table-9
- source: US7050223B1
- example: Table 9
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- wavelength_um: 0.266
- reading: AI

## Description

A tube lens by Leica Microsystems Semiconductor GmbH from the patent "DUV-capable microscope
objective with parfocal IR focus". It has 4 elements with spherical surfaces only. The focal length
is 200 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 266 nm.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.039 | 3 | 1.499683 | element 1, quartz glass |
| 2 | -54.803 | 11.984 | air |  |
| 3 | -41.635 | 2.51 | 1.462093 | element 2, CaF2 |
| 4 | 67.958 | 3 | 1.499683 | element 3, quartz glass |
| 5 | -162.805 | 33.646 | air |  |
| 6 | infinity | 26 | 1.499683 | element 4, quartz glass |
| 7 | infinity | 119.03 | air | to the image |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 119.03 | mm | 0.476 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent prints a field number of 11.
