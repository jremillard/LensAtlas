# Camera lens, 10 elements, 28.6 mm, f/1.4

- lens: US5589988A/table-4
- source: US5589988A
- example: Table 4 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.6
- f_number: 1.4
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus-type wide angle lens system having a
fixed front lens group and a movable rear lens group". It has 10 elements and one aspheric surface.
The focal length is 28.6 mm at f/1.4, with a half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.917 | 2 | 1.84042 / 43.3 | element 1 |
| 2 | 33.072 | 7.8 | air |  |
| 3 | 96.036 | 2 | 1.84042 / 43.34 | element 2 |
| 4 | 43.058 | 7.3 | air |  |
| 5 | -350.144 | 9.31 | 1.5168 / 64.12 | element 3 |
| 6 | 39.746 | 20 | 1.84042 / 43.34 | element 4 |
| 7 | -71.04 | 7 | air |  |
| 8 | 36.861 | 7.5 | 1.80218 / 44.69 | element 5 |
| 9 | -482.972 | 2 | 1.79504 / 28.56 | element 6 |
| 10 | 53.29 | 9.68 | air |  |
| 11 | infinity | 8.42 | air | stop |
| 12 | -25.253 | 2 | 1.86074 / 23 | element 7 |
| 13 | 550 | 6.3 | 1.84042 / 43.3 | element 8 |
| 14 | -67.714 | 0.6 | air |  |
| 15 | -7898.92 | 4.5 | 1.77279 / 49.44 | element 9, asphere |
| 16 | -36.533 | 0.2 | air |  |
| 17 | -108.899 | 4.5 | 1.7481 / 52.06 | element 10 |
| 18 | -41.522 | 38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A8 |
|---|---|---|---|
| 15 | -0.20537000000000005 | -8.365531E-06 | 7.9568E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6 | mm | 0.114 | printed | the lens table of Table 4 |
| bf | paraxial focus from the last surface of the table |  | 38 | mm | 0.152 | printed | the lens table of Table 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05589988-4.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
