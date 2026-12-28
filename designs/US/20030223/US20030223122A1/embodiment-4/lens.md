# Camera lens, 12 elements, 77.25 mm, f/4.6

- lens: US20030223122A1/embodiment-4
- source: US20030223122A1
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.25
- f_number: 4.6
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 77.25 mm at f/4.6, with a half field of 16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.915 | 5.76 | 1.51633 / 64.1 | element 1 |
| 2 | 532.171 | 0.1 | air |  |
| 3 | 89.348 | 1.6 | 1.80518 / 25.4 | element 2 |
| 4 | 54.347 | 1.23 | air |  |
| 5 | 67.132 | 6.37 | 1.51633 / 64.1 | element 3 |
| 6 | -2630.845 | 2.85 | air |  |
| 7 | -442.085 | 1.2 | 1.734 / 51.5 | element 4 |
| 8 | 18.713 | 4.76 | 1.80518 / 25.4 | element 5 |
| 9 | 55.149 | 2.75 | air |  |
| 10 | -52.066 | 1 | 1.8061 / 40.9 | element 6 |
| 11 | 187.704 | 29.05 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 34.305 | 4.75 | 1.48749 / 70.2 | element 7 |
| 14 | -120.745 | 0.1 | air |  |
| 15 | 28.015 | 5.29 | 1.51633 / 64.1 | element 8 |
| 16 | -135.711 | 1.1 | 1.80518 / 25.4 | element 9 |
| 17 | 55.039 | 1.23 | air |  |
| 18 | 65.753 | 2 | 1.52538 / 56.3 | element 10 |
| 19 | 80.111 | 21.12 | air | asphere |
| 20 | 47.926 | 3.2 | 1.64769 / 33.8 | element 11 |
| 21 | -47.926 | 4.64 | air |  |
| 22 | -25.014 | 1.1 | 1.804 / 46.6 | element 12 |
| 23 | 252.943 | 58.3057 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | 7.8128E-06 | 1.3296E-09 | 7.7529E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.25 | mm | 0.309 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20030223122_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
