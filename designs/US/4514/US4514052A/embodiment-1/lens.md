# Camera lens, 7 elements, 100 mm

- lens: US4514052A/embodiment-1
- source: US4514052A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "High speed objective lens system
with an aspheric surface". It has 7 elements and one aspheric surface. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 16 behind surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.157 | 11.982 | 1.7885 / 45.68 | element 1 |
| 2 | 281.998 | 0.398 | air |  |
| 3 | 79.065 | 15.219 | 1.744 / 44.93 | element 2, asphere |
| 4 | 336.229 | 5.667 | 1.6398 / 34.55 | element 3 |
| 5 | 39.365 | 33.501 | air |  |
| 6 | -36.255 | 3.779 | 1.733 / 28.24 | element 4 |
| 7 | 258.131 | 17.728 | 1.7725 / 49.77 | element 5 |
| 8 | -57.973 | 0.29 | air |  |
| 9 | -356.298 | 9.708 | 1.7725 / 49.77 | element 6 |
| 10 | -84.313 | 0.29 | air |  |
| 11 | 240.134 | 6.213 | 1.7725 / 49.77 | element 7 |
| 12 | -323.023 | 72.2422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.129681E-07 | -1.817826E-11 | 6.096011E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04514052-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
