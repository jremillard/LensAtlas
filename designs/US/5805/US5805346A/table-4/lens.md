# Microscope tube lens, 4 elements, 200 mm

- lens: US5805346A/table-4
- source: US5805346A
- example: Table 4
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by Nikon Corporation from the patent "Fluid immersion microscope objective
lens". It has 4 elements with spherical surfaces only. The focal length is 200 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 5.
- Field: image heights up to 9.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.038 | 7.05 | 1.6172 / 54.01 | element 1 |
| 2 | -80.027 | 1.75 | 1.7495 / 35.19 | element 2 |
| 3 | 296.026 | 6.5 | air |  |
| 4 | 48.003 | 6.8 | 1.72 / 50.19 | element 3 |
| 5 | -190.064 | 2 | 1.54739 / 53.48 | element 4 |
| 6 | 32.183 | 165.91971 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | table or the text next to it |

## Printed but not compared

- Back focus 167.438. The table gives 165.92.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
- Aperture: it is 2 × focal length × numerical aperture of the objective, 2 × 2 × 1.25.
