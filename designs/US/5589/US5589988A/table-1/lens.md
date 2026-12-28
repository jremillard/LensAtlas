# Camera lens, 8 elements, 35.7 mm, f/1.4

- lens: US5589988A/table-1
- source: US5589988A
- example: Table 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.7
- f_number: 1.4
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus-type wide angle lens system having a
fixed front lens group and a movable rear lens group". It has 8 elements and one aspheric surface.
The focal length is 35.7 mm at f/1.4, with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.725 | 2 | 1.744 / 45.06 | element 1 |
| 2 | 32.475 | 10.3 | air |  |
| 3 | -115.404 | 16 | 1.51823 / 58.96 | element 2 |
| 4 | 40.129 | 8 | 1.84042 / 43.34 | element 3 |
| 5 | -107.748 | 7.2 | air |  |
| 6 | 39.726 | 9 | 1.84042 / 43.34 | element 4 |
| 7 | -104.146 | 3.44 | 1.7552 / 27.64 | element 5 |
| 8 | 71.207 | 5.03 | air |  |
| 9 | infinity | 8.3 | air | stop |
| 10 | -30.361 | 1.56 | 1.86074 / 23 | element 6 |
| 11 | 142.08 | 1.3 | air |  |
| 12 | 351.791 | 10.73 | 1.80411 / 46.43 | element 7, asphere |
| 13 | -39.085 | 0.23 | air |  |
| 14 | -805.824 | 4.8 | 1.7481 / 52.06 | element 8 |
| 15 | -41.086 | 38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.3693900000000001 | -1.098501E-05 | 1.722887E-08 | -6.410003E-11 | 1.343541E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.7 | mm | 0.143 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 38 | mm | 0.152 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05589988-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d5 = 7.2, 1.14; d8 = 5.03, 3.75.
