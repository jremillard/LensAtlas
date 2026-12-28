# Camera lens, 9 elements, 31.8 mm, f/1.8

- lens: US6560042B2/embodiment-3
- source: US6560042B2
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.8
- f_number: 1.8
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system and a focusing method
thereof". It has 9 elements and one aspheric surface. The focal length is 31.8 mm at f/1.8, with a
half field of 34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7 | 4.68 | 1.72916 / 54.7 | element 1 |
| 2 | -5402.519 | 0.1 | air |  |
| 3 | 195.22 | 1.67 | 1.76182 / 26.5 | element 2 |
| 4 | 33.385 | 3.13 | air |  |
| 5 | 93 | 1.3 | 1.618 / 63.4 | element 3 |
| 6 | 23.44 | 12.29 | air |  |
| 7 | 38.68 | 5 | 1.801 / 35 | element 4 |
| 8 | -126.23 | 5.46 | air |  |
| 9 | -43.081 | 1.9 | 1.51742 / 52.4 | element 5 |
| 10 | 18.044 | 9.39 | 1.804 / 46.6 | element 6 |
| 11 | -72.46 | 1.2 | air |  |
| 12 | infinity | 6.86 | air | stop |
| 13 | -20.415 | 1.6 | 1.84666 / 23.8 | element 7 |
| 14 | 36.65 | 4.74 | 1.7275 / 40.3 | element 8 |
| 15 | -48.519 | 0.1 | air | asphere |
| 16 | 1937.471 | 4.42 | 1.7725 / 49.6 | element 9 |
| 17 | -25.427 | 36.9039 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 1.983E-05 | 2.547E-08 | 9.113E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.8 | mm | 0.127 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006560042_Example03P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
