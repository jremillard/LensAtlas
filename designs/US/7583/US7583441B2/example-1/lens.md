# Camera lens, 13 elements, 57.634 mm, f/2.8

- lens: US7583441B2/example-1
- source: US7583441B2
- example: Example 1 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57.634
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens system and image pickup
apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 57.634 mm at f/2.8, with
a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 9.23727 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1932.81465 | 1.49487 | 1.651597 / 58.55 | element 1, asphere |
| 2 | 31.13551 | 9.00143 | air |  |
| 3 | 205.68949 | 3.92331 | 1.806098 / 40.92 | element 2 |
| 4 | -42.70953 | 0.18255 | air |  |
| 5 | 43.05081 | 6.18282 | 1.651597 / 58.55 | element 3 |
| 6 | -45.09328 | 1.8368 | 1.84666 / 23.78 | element 4 |
| 7 | 1086.82486 | 1.64598 | air |  |
| 8 | 317.64997 | 1.39107 | 1.834807 / 42.72 | element 5 |
| 9 | 30.27889 | 3.8627 | air |  |
| 10 | -30.52061 | 2.50425 | 1.651597 / 58.55 | element 6 |
| 11 | 32.242 | 8.02303 | 1.799516 / 42.22 | element 7 |
| 12 | -30.92281 | 29.64814 | air |  |
| 13 | 84.23539 | 3.84201 | 1.603112 / 60.64 | element 8 |
| 14 | -48.37233 | 0.12621 | air |  |
| 15 | 59.95165 | 4.70546 | 1.58913 / 61.14 | element 9 |
| 16 | -41.4104 | 1.17092 | 1.84666 / 23.78 | element 10 |
| 17 | 1069.69215 | 1.37891 | air |  |
| 18 | 210.78955 | 1.17092 | 1.754998 / 52.32 | element 11 |
| 19 | 24.74252 | 2.98722 | air |  |
| 20 | 28.58623 | 3.32356 | 1.755199 / 27.51 | element 12 |
| 21 | 45 | 2.38804 | air |  |
| 22 | 54.72372 | 1.97583 | 1.517417 / 52.43 | element 13 |
| 23 | 51.19978 | 37.4882 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -5.28031E-06 | -1.08639E-09 | 3.0605E-11 | -8.16631E-14 | 7.11577E-17 |
| 23 | 0 | 1.38831E-06 | -5.92801E-09 | -9.25603E-12 | 2.38886E-13 | -6.26447E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.634 | mm | 0.231 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07583441-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- In the patent the stop is a surface of its own. It prints both parts of the space: 9.23727 to the
  stop and 20.41087 from there.
