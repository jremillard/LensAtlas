# Tube lens, 3 elements, 200 mm

- lens: US7050223B1/table-5
- source: US7050223B1
- example: Table 5
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- wavelength_um: 0.248
- reading: AI

## Description

A tube lens by Leica Microsystems Semiconductor GmbH from the patent "DUV-capable microscope
objective with parfocal IR focus". It has 3 elements with spherical surfaces only. The focal length
is 200 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 248 nm.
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
| 1 | 135.231 | 3 | 1.508551 | element 1, quartz glass |
| 2 | -135.231 | 12.47 | air |  |
| 3 | -52.005 | 2.5 | 1.468033 | element 2, CaF2 |
| 4 | 63.537 | 3 | 1.508551 | element 3, quartz glass |
| 5 | -91.104 | 180 | air | to the image |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 180 | mm | 0.72 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent prints a field number of 11.
