# Microscope objective, 16 elements, 1.8 mm

- lens: US9323036B2/example-1
- source: US9323036B2
- example: Example 1 in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective and
microscope using the same". It has 16 elements with spherical surfaces only. The focal length is 1.8
mm.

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
| 1 | infinity | 0.15 | 1.788 / 47.37 |  |
| 2 | infinity | 0.125 | 1.78036 / 19.07 |  |
| 3 | infinity | 0.6 | 1.788 / 47.37 | element 1 |
| 4 | -3 | 2 | 1.883 / 40.76 | element 2 |
| 5 | -2.2113 | 0.2 | air |  |
| 6 | -9.2878 | 2.9694 | 1.883 / 40.76 | element 3 |
| 7 | -5.6822 | 0.2 | air |  |
| 8 | -11.736 | 2.395 | 1.497 / 81.54 | element 4 |
| 9 | -7.7957 | 0.5 | air |  |
| 10 | 15.1688 | 6.585 | 1.43875 / 94.93 | element 5 |
| 11 | -7.7274 | 1.3 | 1.673 / 38.15 | element 6 |
| 12 | 84.3318 | 4.2321 | 1.43875 / 94.93 | element 7 |
| 13 | -10.6638 | 0.55 | air |  |
| 14 | 24.0333 | 1.3 | 1.63775 / 42.41 | element 8 |
| 15 | 7.0218 | 5.8915 | 1.43875 / 94.93 | element 9 |
| 16 | -15.9911 | 0.2 | air |  |
| 17 | 12.1854 | 4.023 | 1.497 / 81.54 | element 10 |
| 18 | -8.8933 | 0.95 | 1.6134 / 44.27 | element 11 |
| 19 | 10.3207 | 0.2 | air |  |
| 20 | 4.783 | 4.1228 | 1.497 / 81.54 | element 12 |
| 21 | -6.4368 | 1.35 | 1.63775 / 42.41 | element 13 |
| 22 | 2.5014 | 2.4057 | air |  |
| 23 | -3.4454 | 0.8 | 1.6134 / 44.27 | element 14 |
| 24 | 154.6515 | 2.2255 | air |  |
| 25 | infinity | 1.01 | 1.6134 / 44.27 | element 15 |
| 26 | 12.2963 | 3.126 | 1.738 / 32.26 | element 16 |
| 27 | -8.9978 | -29.3527 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US09323036-2.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 2: 0.125 here, 0.126589 there; index
  of surface 2: 1.78036 here, 1.78468 there.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d9 = 0.5, 0.59456; d13 = 0.55, 0.45544.
