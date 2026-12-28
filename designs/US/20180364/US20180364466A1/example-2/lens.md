# Microscope objective, 11 elements, 3.628 mm

- lens: US20180364466A1/example-2
- source: US20180364466A1
- example: Example 2 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.628
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "OBJECTIVE". It has 11 elements with
spherical surfaces only. The focal length is 3.628 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: the lens table does not say where it is.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.6575 | 3.941 | 1.84619 / 46.62 | element 1 |
| 2 | -8.338 | 0.4 | air |  |
| 3 | 14.3452 | 6.122 | 1.44645 / 94.93 | element 2 |
| 4 | -8.5948 | 1.5 | 1.58604 / 56.36 | element 3 |
| 5 | -15.2733 | 0.4 | air |  |
| 6 | infinity | 1.4 | 1.7958 / 40.1 | element 4 |
| 7 | 9.1992 | 5.038 | 1.44645 / 94.93 | element 5 |
| 8 | -16.0599 | 0.3 | air |  |
| 9 | 21.1726 | 4.432 | 1.44645 / 94.93 | element 6 |
| 10 | -9.2601 | 1.3 | 1.68331 / 39.68 | element 7 |
| 11 | -38.588 | 0.3 | air |  |
| 12 | 11.5352 | 6.27 | 1.50721 / 81.54 | element 8 |
| 13 | -6.3486 | 5.149 | 1.49898 / 70.23 | element 9 |
| 14 | 7.054 | 1.823 | air |  |
| 15 | infinity | 3.222 | 1.87658 / 22.76 | element 10 |
| 16 | -5.4477 | 1 | 1.79918 / 49.6 | element 11 |
| 17 | 10.0271 | -6.3349 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.628 | mm | 0.0145 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20180364466-2.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.84619 here, 1.816 there; index of
  surface 6: 1.7958 here, 1.762 there; index of surface 10: 1.68331 here, 1.65412 there; index of
  surface 15: 1.87658 here, 1.8081 there; index of surface 16: 1.79918 here, 1.7725 there.
