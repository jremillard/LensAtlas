# Camera lens, 9 elements, 30.9 mm, f/1.8

- lens: US6560042B2/embodiment-2
- source: US6560042B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 1.8
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system and a focusing method
thereof". It has 9 elements and one aspheric surface. The focal length is 30.9 mm at f/1.8, with a
half field of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.098 | 4.98 | 1.72916 / 54.7 | element 1 |
| 2 | 6866.103 | 0.1 | air |  |
| 3 | 198.61 | 1.67 | 1.68893 / 31.1 | element 2 |
| 4 | 25.334 | 5.03 | air |  |
| 5 | 86.361 | 1.2 | 1.618 / 63.4 | element 3 |
| 6 | 23.386 | 10.13 | air |  |
| 7 | 34.941 | 5 | 1.801 / 35 | element 4 |
| 8 | -131.56 | 5.41 | air |  |
| 9 | -41.702 | 1.7 | 1.51742 / 52.4 | element 5 |
| 10 | 17.768 | 9.2 | 1.804 / 46.6 | element 6 |
| 11 | -73.924 | 0.7 | air |  |
| 12 | infinity | 5.79 | air |  |
| 13 | -23.632 | 1.69 | 1.84666 / 23.8 | element 7, stop |
| 14 | 29.795 | 5.06 | 1.7275 / 40.3 | element 8 |
| 15 | -54.008 | 0.1 | air | asphere |
| 16 | 523.668 | 4.1 | 1.7725 / 49.6 | element 9 |
| 17 | -27.472 | 37.1307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 1.985E-05 | 3.239E-08 | 4.715E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06560042-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
