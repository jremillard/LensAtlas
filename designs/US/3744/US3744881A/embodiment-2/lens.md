# Microscope objective, 5 elements, 37.9 mm

- lens: US3744881A/embodiment-2
- source: US3744881A
- example: Embodiment 2 in text.md
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "MICROSCOPIC OBJECTIVE". It has
5 elements with spherical surfaces only. The focal length is 37.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.8 | 2.9 | 1.7408 / 27.7 | element 1 |
| 2 | -14 | 8 | air |  |
| 3 | -10.49 | 1.4 | 1.67 / 57.3 | element 2 |
| 4 | 9.37 | 2.5 | 1.6034 / 38 | element 3 |
| 5 | -21.56 | 16.5 | air |  |
| 6 | 35.61 | 1.4 | 1.6034 / 38 | element 4 |
| 7 | 11.75 | 2.5 | 1.4866 / 84.5 | element 5 |
| 8 | -18.11 | 66.7441 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.9 | mm | 0.152 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US03744881-2.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
