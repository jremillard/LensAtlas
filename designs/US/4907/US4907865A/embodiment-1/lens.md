# Symmetrical copying lens, 6 elements, magnification 0.5 to 2

- lens: US4907865A/embodiment-1
- source: US4907865A
- example: Embodiment 1 in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Variable magnification duplicator
lens system". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/5.6,
with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- All lengths are given for a shortest focal length of 1.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.188 | 0.04 | 1.6485 / 53 | element 1 |
| 2 | 0.292 | 0.004 | air |  |
| 3 | 0.18 | 0.019 | 1.76182 / 26.5 | element 2 |
| 4 | 0.136 | 0.054 | air |  |
| 5 | 0.547 | 0.013 | 1.51633 / 64.1 | element 3 |
| 6 | 0.663 | 0.064 | air |  |
| 7 | -0.663 | 0.013 | 1.51633 / 64.1 | element 4 |
| 8 | -0.547 | 0.054 | air |  |
| 9 | -0.136 | 0.019 | 1.76182 / 26.5 | element 5 |
| 10 | -0.18 | 0.004 | air |  |
| 11 | -0.292 | 0.04 | 1.6485 / 53 | element 6 |
| 12 | -0.188 | 0.8114396 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0059 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints indices N2 to N6 in the lines of the next surfaces. The lens is symmetrical: six
  single elements, surfaces 1-2, 3-4 ... 11-12.
- The spaces are those for magnification -1. For -0.5 and -2 the difference between spaces 2 and 10
  changes by 0.0026.
- The table was read by an AI from the text of the patent and traced before it was taken.
