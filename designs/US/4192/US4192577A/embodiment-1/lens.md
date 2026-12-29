# Zoom lens, 12 elements, 131.5 to 51.5 mm, f/3.6

- lens: US4192577A/embodiment-1
- source: US4192577A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 131.5 to 51.5
- f_number: 3.6
- half_field_deg: 9 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 131.5 to 51.5 mm at f/3.6, with a half
field of 9 to 23.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 13, at the distance s13 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | s13 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 131.5 | 3.6 | 9 | 34.69 | 3.67 | 2.5 | 1.75 | 44.552 |
| 2 | 51.5 | 3.6 | 23.5 | 1.09 | 30.19 | 9.57 | 8.82 | 44.5739 |

The spaces d change between the positions. Their numbers are those of the surface before them. s13 is
the part of d13 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.86 | 1.7 | 1.8052 / 25.4 | element 1 |
| 2 | 46.23 | 5.9 | 1.67 / 57.1 | element 2 |
| 3 | 148.12 | 0.1 | air |  |
| 4 | 70.02 | 4.6 | 1.6783 / 49 | element 3 |
| 5 | 580 | d5 | air |  |
| 6 | -683.8 | 1.3 | 1.6968 / 55.5 | element 4 |
| 7 | 22.73 | 4.6 | air |  |
| 8 | -268.06 | 1.2 | 1.6583 / 58.5 | element 5 |
| 9 | 72.97 | 0.5 | air |  |
| 10 | 33.01 | 3 | 1.8052 / 25.4 | element 6 |
| 11 | 103 | d11 | air |  |
| 12 | -43.55 | 1.2 | 1.67 / 57.1 | element 7 |
| 13 | -104.04 | d13 | air |  |
| 14 | 90.98 | 4.5 | 1.6214 / 61.3 | element 8 |
| 15 | -54.03 | 0.1 | air |  |
| 16 | 36.97 | 6.5 | 1.5168 / 64 | element 9 |
| 17 | -45.15 | 2 | 1.8074 / 31.6 | element 10 |
| 18 | 375.3 | 27.5 | air |  |
| 19 | 295.8 | 4 | 1.6214 / 61.3 | element 11 |
| 20 | -48.74 | 7.05 | air |  |
| 21 | -24.41 | 2 | 1.67 / 47.2 | element 12 |
| 22 | -56.36 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 131.5 | mm | 0.526 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 51.5 | mm | 0.206 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004192577_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
