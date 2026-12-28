# Zoom lens, 8 elements, 3.249 to 9.744 mm, f/2.72 to 4.86

- lens: US7085070B2/embodiment-1
- source: US7085070B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.249 to 9.744
- f_number: 2.72 to 4.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging device having
the same". It has 8 elements and 4 aspheric surfaces. The focal length is 3.249 to 9.744 mm at
f/2.72 to 4.86. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 3.2488 | 2.7241 | not given | 0.898 | 9.70505 | 1.70893 | 1 |
| 2 | 5.63959 | 3.4516 | not given | 3.28004 | 4.27059 | 4.75924 | 1 |
| 3 | 9.74406 | 4.8572 | not given | 0.90004 | 0.89565 | 10.5163 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.5439 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 6.2081 | 1.7 | air | asphere |
| 3 | infinity | 6.8 | air |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 12.7178 | 1.55 | 1.72916 / 54.68 | element 2 |
| 6 | -72.0943 | d6 | air |  |
| 7 | -9.2239 | 0.7 | 1.6968 / 55.53 | element 3 |
| 8 | 6.5 | 1.35 | 1.84666 / 23.78 | element 4 |
| 9 | 18.7314 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 4.79 | 3 | 1.7432 / 49.34 | element 5 |
| 12 | -8 | 0.7 | 1.84666 / 23.78 | element 6 |
| 13 | 11.8703 | 0.3 | air |  |
| 14 | 8.3986 | 1 | 1.6935 / 53.21 | element 7, asphere |
| 15 | 19.574 | d15 | air | asphere |
| 16 | infinity | 4.4 | air |  |
| 17 | -6.4029 | 1 | 1.58313 / 59.38 | element 8 |
| 18 | -5.3597 | 0.7 | air | asphere |
| 19 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.3011E-04 | 6.3666E-06 | -6.2546E-07 |
| 14 | 0 | 2.9509E-04 | 5.8599E-05 | 3.9534E-06 |
| 15 | 0 | 4.1434E-03 | 1.3121E-04 | 4.6939E-05 |
| 18 | 0 | 1.825E-03 | 1.0823E-04 | -2.0337E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2488 | mm | 0.013 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 5.63959 | mm | 0.0226 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 9.74406 | mm | 0.039 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07085070-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
