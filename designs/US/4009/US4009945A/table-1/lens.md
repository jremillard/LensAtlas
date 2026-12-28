# Microscope objective, 9 elements, 3.107 mm

- lens: US4009945A/table-1
- source: US4009945A
- example: Table 1 in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.107
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective from the patent "Microscope objective". It has 9 elements with spherical
surfaces only. The focal length is 3.107 mm.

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
| 1 | -1.14 | 2.26 | 1.694 / 54.6 | element 1 |
| 2 | -1.885 | 0.1 | air |  |
| 3 | -14.79 | 1.92 | 1.48772 / 81.6 | element 2 |
| 4 | -3.701 | 0.4 | air |  |
| 5 | -319.38 | 1 | 1.67764 / 32 | element 3 |
| 6 | 5.95 | 4.15 | 1.48772 / 81.6 | element 4 |
| 7 | -6.3 | 2.1 | air |  |
| 8 | 64.735 | 1 | 1.61771 / 50.8 | element 5 |
| 9 | 5.54 | 3.2 | 1.48772 / 81.6 | element 6 |
| 10 | -13.164 | 16 | air |  |
| 11 | -11.077 | 1 | 1.51 / 60.9 | element 7 |
| 12 | 80.49 | 7.3 | air |  |
| 13 | infinity | 1 | 1.59167 / 52.9 | element 8 |
| 14 | 8.024 | 3.5 | 1.53604 / 51.4 | element 9 |
| 15 | -23.79 | -29.9068 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1065 | mm | 0.0124 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04009945-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
