# Microscope objective, 14 elements, 17.98 mm

- lens: US8350904B2/embodiment-5
- source: US8350904B2
- example: Embodiment 5 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Microscope for virtual-slide creating
system". It has 14 elements with spherical surfaces only. The focal length is 17.98 mm.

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
| 1 | infinity | 0.17 | 1.521 / 56.02 |  |
| 2 | infinity | 1.1279 | air |  |
| 3 | -7.0516 | 5.7708 | 1.83481 / 42.71 | element 1 |
| 4 | -6.9771 | 8.1166 | 1.6779 / 55.34 | element 2 |
| 5 | -10.3743 | 0.2919 | air |  |
| 6 | -60.6772 | 4.4545 | 1.56907 / 71.3 | element 3 |
| 7 | -24.4816 | 0.9221 | air |  |
| 8 | 24.4853 | 9.1035 | 1.497 / 81.54 | element 4 |
| 9 | -25.8669 | 1.1724 | 1.6134 / 44.27 | element 5 |
| 10 | 24.5253 | 6.8945 | 1.43875 / 94.93 | element 6 |
| 11 | -42.3002 | 0.1237 | air |  |
| 12 | 93.3973 | 1.5162 | 1.7725 / 49.6 | element 7 |
| 13 | 16.3 | 11.1972 | 1.43875 / 94.93 | element 8 |
| 14 | -23.158 | 0.1 | air |  |
| 15 | 20.5004 | 6.0817 | 1.43875 / 94.93 | element 9 |
| 16 | -75.1969 | 1.4623 | 1.6134 / 44.27 | element 10 |
| 17 | 17.6631 | 8.0005 | air |  |
| 18 | -13.4674 | 2.2529 | 1.6779 / 55.34 | element 11 |
| 19 | 269.0801 | 6.7506 | 1.43875 / 94.93 | element 12 |
| 20 | -23.1951 | 0.4711 | air |  |
| 21 | -49.4408 | 2.8792 | 1.51633 / 64.14 | element 13 |
| 22 | -89.4578 | 6.2002 | 1.673 / 38.15 | element 14 |
| 23 | -23.6639 | -49.0751 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.98 | mm | 0.0719 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08350904-5.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
