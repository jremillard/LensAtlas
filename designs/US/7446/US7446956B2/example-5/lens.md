# Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.84 to 5.6

- lens: US7446956B2/example-5
- source: US7446956B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.81 to 16.5
- f_number: 2.84 to 5.6
- half_field_deg: 38.7 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 7 elements and 4 aspheric surfaces. The focal length is 4.81 to 16.5
mm at f/2.84 to 5.6, with a half field of 38.7 to 12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.81 | 2.84 | 38.7 | 15.99579 | 3.95555 | 0.525053 |
| 2 | 8.8 | not given | not given | 7.01814 | 8.93301 | 0.525166 |
| 3 | 16.5 | 5.6 | 12.3 | 1.96755 | 18.53865 | 0.525535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 1.1 | 1.8208 / 42.71 | element 1 |
| 2 | 4.9347 | 2.8 | air | asphere |
| 3 | 12.9259 | 1.75 | 1.9068 / 21.15 | element 2, asphere |
| 4 | 35.9751 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.9064 | 1.6 | 1.6935 / 53.22 | element 3, asphere |
| 7 | -185.6734 | 0.3 | air |  |
| 8 | 9.0667 | 1.75 | 1.816 / 46.63 | element 4 |
| 9 | -10.7695 | 0.6 | 1.90366 / 31.31 | element 5 |
| 10 | 4.1588 | 0.7 | air |  |
| 11 | 17.0912 | 1.3 | 1.51742 / 52.32 | element 6 |
| 12 | -18.8274 | d12 | air |  |
| 13 | 25 | 1.7 | 1.456 / 91.2 | element 7 |
| 14 | -18.9097 | 3.89101 | air | asphere |
| 15 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.85 | 3.5287E-04 | 4.6332E-06 | -1.5019E-07 | 1.1083E-09 |
| 3 | 0.83 | 9.7315E-05 | 0 | 0 | 0 |
| 6 | -0.577 | -6.3167E-05 | 0 | 0 | 0 |
| 14 | 2.7977 | 1.3335E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
