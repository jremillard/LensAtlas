# Projection lens, 17 elements, 1.8 mm, f/2.8

- lens: US8379316B2/example-2
- source: US8379316B2
- example: Example 2 in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2.8
- half_field_deg: 16.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements with spherical surfaces only. The focal
length is 1.8 mm at f/2.8, with a half field of 16.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.7664 behind surface 20, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4301 | 0.3625 | 1.713 / 53.9 | element 1 |
| 2 | 15.6711 | 0.0085 | air |  |
| 3 | 3.1397 | 0.1108 | 1.497 / 81.6 | element 2 |
| 4 | 1.5155 | 0.4185 | air |  |
| 5 | 13.3186 | 0.0959 | 1.80809 / 22.8 | element 3 |
| 6 | 1.8999 | 0.3965 | air |  |
| 7 | -7.1134 | 0.0937 | 1.618 / 63.3 | element 4 |
| 8 | 2.3527 | 0.4649 | air |  |
| 9 | -4.9059 | 0.1917 | 1.801 / 35 | element 5 |
| 10 | -1.9268 | 0.0044 | air |  |
| 11 | -1.8949 | 0.0896 | 1.48749 / 70.2 | element 6 |
| 12 | 3.9722 | 0.0259 | air |  |
| 13 | 3.0321 | 0.1783 | 1.72916 / 54.7 | element 7 |
| 14 | 25.1959 | 0.0837 | air |  |
| 15 | 5.2717 | 0.0746 | 1.480012 / 65.6 | element 8 |
| 16 | 2.8608 | 0.0875 | air |  |
| 17 | 3.8337 | 0.1858 | 1.772253 / 38.1 | element 9 |
| 18 | -12.1234 | 0.4488 | air |  |
| 19 | 5.9784 | 0.1827 | 1.43875 / 94.9 | element 10 |
| 20 | -5.6882 | 2.8264 | air |  |
| 21 | -1.1686 | 0.0626 | 1.707005 / 34 | element 11 |
| 22 | -1.9278 | 0.054 | air |  |
| 23 | -4.2446 | 0.1381 | 1.648611 / 58 | element 12 |
| 24 | -1.613 | 0.0342 | air |  |
| 25 | -13.1394 | 0.1647 | 1.497 / 81.6 | element 13 |
| 26 | -1.8797 | 0.0291 | air |  |
| 27 | -2.3741 | 0.0537 | 1.804 / 46.6 | element 14 |
| 28 | 2.8444 | 0.1319 | air |  |
| 29 | 3.5115 | 0.2379 | 1.43875 / 94.9 | element 15 |
| 30 | -4.0695 | 0.0211 | air |  |
| 31 | 7.623 | 0.2325 | 1.497 / 81.6 | element 16 |
| 32 | -3.1181 | 1.8324 | air |  |
| 33 | 3.151 | 0.1947 | 1.587712 / 61.3 | element 17 |
| 34 | -601.6892 | 0.3593 | air |  |
| 35 | infinity | 3 | 1.51633 / 64.1 |  |
| 36 | infinity | 0.0001 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US08379316-2.zmx` from the page
  [projectors](https://www.lens-designs.com/projectors) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 15: 1.48001 here, 1.4645 there; index of
  surface 19: 1.43875 here, 1.43385 there; index of surface 21: 1.70701 here, 1.69981 there; index
  of surface 23: 1.64861 here, 1.6516 there; index of surface 29: 1.43875 here, 1.43385 there.
