# Tube lens, 3 elements, 200 mm

- lens: US7019910B2/table-7
- source: US7019910B2
- example: Table 7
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

A tube lens by Leica Microsystems Semiconductor GmbH from the patent "Inspection microscope and
objective for an inspection microscope". It has 3 elements with spherical surfaces only. The focal
length is 200 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 248 nm.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not read here. Use surface 1. No expected value depends on it.
- Aperture: not read from the patent. No expected value depends on it. Use F/20 for drawings.
- Field: not read here.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.982 | 3 | 1.508551 | element 1, quartz glass |
| 2 | -60.42 | 12.1575 | air |  |
| 3 | -44.65 | 2.5 | 1.468033 | element 2, CaF2 |
| 4 | 76.103 | 0.1 | air |  |
| 5 | 76.103 | 3 | 1.508551 | element 3, quartz glass |
| 6 | -191.422 | 169.6484 | air | to the image |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 169.6484 | mm | 0.679 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
