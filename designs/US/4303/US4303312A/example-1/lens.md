# Camera lens, 15 elements, 72.15 mm, f/3.5

- lens: US4303312A/example-1
- source: US4303312A
- example: Example 1 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.15
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "Photographic objective of continuously
variable focal length". It has 15 elements with spherical surfaces only. The focal length is 72.15
mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.4 behind surface 21, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.123 | 3.8 | 1.80517 / 25.43 | element 1 |
| 2 | 53.858 | 7.8 | 1.5168 / 64.17 | element 2 |
| 3 | 199.522 | 0.1 | air |  |
| 4 | 81.163 | 7 | 1.52341 / 51.49 | element 3 |
| 5 | -956.76 | 1.2 | air |  |
| 6 | -446.7 | 1.6 | 1.691 / 54.71 | element 4 |
| 7 | 31.851 | 5.5 | air |  |
| 8 | -125.885 | 2.5 | 1.691 / 54.71 | element 5 |
| 9 | 112.204 | 1.4 | air |  |
| 10 | 50.844 | 4.8 | 1.6727 / 32.21 | element 6 |
| 11 | -260.6 | 35.672 | air |  |
| 12 | -66.834 | 1.8 | 1.691 / 54.71 | element 7 |
| 13 | 51.958 | 4.5 | 1.68893 / 31.18 | element 8 |
| 14 | 3073 | 17.054 | air |  |
| 15 | 118.844 | 5.2 | 1.61272 / 58.63 | element 9 |
| 16 | -93.056 | 0.1 | air |  |
| 17 | 78.861 | 4.8 | 1.55232 / 63.46 | element 10 |
| 18 | -370.55 | 0.1 | air |  |
| 19 | 52.703 | 6.8 | 1.48749 / 70.41 | element 11 |
| 20 | -98.572 | 2.7 | 1.80518 / 25.43 | element 12 |
| 21 | 118.844 | 28 | air |  |
| 22 | 39.809 | 2.6 | 1.54814 / 45.75 | element 13 |
| 23 | 35.737 | 23.4 | air |  |
| 24 | 84.744 | 4 | 1.54814 / 45.75 | element 14 |
| 25 | -147.48 | 3.7 | air |  |
| 26 | -35.479 | 2.5 | 1.61765 / 55.14 | element 15 |
| 27 | -125.885 | 49.18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.15 | mm | 0.289 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 49.18 | mm | 0.197 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004303312_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the patent only gives the size of the picture.
