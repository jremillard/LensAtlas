# Fisheye lens, 10 elements, 2.96 mm, f/1.8

- lens: US7173776B2/embodiment-1
- source: US7173776B2
- example: Embodiment 1 in text.md
- type: fisheye lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 1.8
- half_field_deg: 89.6
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by PENTAX Corporation from the patent "Fisheye lens system". It has 10 elements with
spherical surfaces only. The focal length is 2.96 mm at f/1.8, with a half field of 89.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 3.328 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.707 | 1.8 | 1.51633 / 64.1 | element 1 |
| 2 | 15.733 | 3.97 | air |  |
| 3 | 24.769 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 10.615 | 3.26 | air |  |
| 5 | 16.814 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 7.735 | 4.18 | air |  |
| 7 | 121.674 | 6.73 | 1.69895 / 30.1 | element 4 |
| 8 | -8.589 | 1.18 | 1.72916 / 54.7 | element 5 |
| 9 | 10.821 | 0.87 | air |  |
| 10 | 25.355 | 7.13 | 1.7552 / 27.5 | element 6 |
| 11 | -25.355 | 8.17 | air |  |
| 12 | 310.905 | 1.04 | 1.84666 / 23.8 | element 7 |
| 13 | 10.209 | 3.84 | 1.72916 / 54.7 | element 8 |
| 14 | -21.803 | 0.1 | air |  |
| 15 | 25.683 | 3.61 | 1.48749 / 70.2 | element 9 |
| 16 | -25.683 | 1.49 | air |  |
| 17 | 13.401 | 3.48 | 1.48749 / 70.2 | element 10 |
| 18 | 15471.231 | 8.86 | air |  |
| 19 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 20 | infinity | -0.0025 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07173776-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
