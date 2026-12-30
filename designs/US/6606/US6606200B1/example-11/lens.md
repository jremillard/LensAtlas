# Zoom lens, 9 elements, 4.1 to 39.43 mm, f/1.85 to 2.88

- lens: US6606200B1/example-11
- source: US6606200B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 39.43
- f_number: 1.85 to 2.88
- half_field_deg: 30.3 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 9 elements and 5 aspheric surfaces. The focal length is 4.1 to 39.43
mm at f/1.85 to 2.88, with a half field of 30.3 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength, taken
  as the d line (587.6 nm), first order. At another wavelength λ the path is φ λ / 0.5876. A negative C2
  focuses. The patent numbers the terms C1 and C2. Here the number is the power of r.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 1.85 | 30.3 | 0.3 | 10.6 | 3.85 | 0.8 | 4.053548 |
| 2 | 13.55 | not given | not given | 6.72 | 4.17 | 2.09 | 2.56 | 4.067000 |
| 3 | 39.43 | 2.88 | 3.5 | 10.49 | 0.4 | 3.6 | 1.05 | 4.082907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.374 | 0.7 | 1.84666 / 23.8 | element 1, asphere |
| 2 | 9.802 | 3.5 | 1.7725 / 49.6 | element 2 |
| 3 | -577.806 | d3 | air | diffractive |
| 4 | 14.959 | 0.5 | 1.883 / 40.8 | element 3 |
| 5 | 3.764 | 2.19 | air |  |
| 6 | -4.896 | 0.5 | 1.7352 / 41.1 | element 4 |
| 7 | 4.881 | 1.6 | 1.84666 / 23.8 | element 5 |
| 8 | -22.491 | d8 | air |  |
| 9 | 7.394 | 2.04 | 1.58913 / 61.2 | element 6 |
| 10 | -270.406 | 0.7 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 8.089 | 0.5 | 1.92286 / 18.9 | element 7 |
| 13 | 4.912 | 2.55 | 1.6691 / 55.4 | element 8 |
| 14 | -14.921 | d14 | air | asphere |
| 15 | -22.774 | 0.7 | 1.58913 / 61.2 | element 9, asphere |
| 16 | 18.22 | 0.75 | air | asphere |
| 17 | infinity | 3.5 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.1931 | -1.027E-05 | -7.405E-08 | 9.386E-11 | 0 |
| 10 | -50290 | 4.198E-04 | 1.749E-05 | -1.105E-06 | 2.832E-08 |
| 14 | -79.54 | -1.633E-03 | 1.916E-04 | -9.034E-06 | 1.122E-07 |
| 15 | -535.2 | 2.537E-03 | -5.526E-05 | 0 | 0 |
| 16 | 21.21 | 6.085E-03 | -5.112E-04 | 3.689E-05 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -8.192E-04 | 2.78E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.02 | printed | table of the variable spaces of Example 11 in text.md |
| f_2 | focal length | position 2 | 13.55 | mm | 0.06 | printed | table of the variable spaces of Example 11 in text.md |
| f_3 | focal length | position 3 | 39.43 | mm | 0.2 | printed | table of the variable spaces of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the diffractive terms the calculated focal lengths are 4.099, 13.551 and 39.436 mm, and the
  image stays in one place within 0.03 mm. The head of the example prints 39.93 for the longest one,
  a misprint for 39.43.
- The table was read by a program, the aspheric and diffractive terms by an AI from the text of the
  patent office.
