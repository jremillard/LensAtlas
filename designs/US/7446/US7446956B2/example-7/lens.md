# Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.86 to 5.6

- lens: US7446956B2/example-7
- source: US7446956B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.81 to 16.5
- f_number: 2.86 to 5.6
- half_field_deg: 38.65 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 7 elements and 4 aspheric surfaces. The focal length is 4.81 to 16.5
mm at f/2.86 to 5.6, with a half field of 38.65 to 12.3 degrees. The table gives 3 positions.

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
| 1 | 4.81 | 2.86 | 38.65 | 15.97893 | 4.58818 | 0.52496 |
| 2 | 8.8 | not given | not given | 7.00128 | 9.56564 | 0.524987 |
| 3 | 16.5 | 5.6 | 12.3 | 1.95069 | 19.17128 | 0.525123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 1.1 | 1.8208 / 42.71 | element 1 |
| 2 | 4.7815 | 2.65 | air | asphere |
| 3 | 11.2971 | 1.75 | 1.9068 / 21.15 | element 2, asphere |
| 4 | 29.0165 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.4216 | 1.6 | 1.6935 / 53.22 | element 3, asphere |
| 7 | -5052.7279 | 0.2 | air |  |
| 8 | 6.7233 | 1.7 | 1.755 / 52.29 | element 4 |
| 9 | -22.5427 | 0.6 | 1.90366 / 31.31 | element 5 |
| 10 | 4.0622 | 0.85 | air |  |
| 11 | 29.5119 | 1.3 | 1.48749 / 70.45 | element 6 |
| 12 | -14.2888 | d12 | air |  |
| 13 | 12.2074 | 1.7 | 1.49782 / 82.56 | element 7, asphere |
| 14 | -447.5037 | 3.2938 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.85 | 1.5038E-04 | 7.2147E-06 | -2.3269E-07 | 3.9491E-09 |
| 3 | 0.975 | -4.715E-05 | 0 | 0 | 0 |
| 6 | -0.4738 | -6.1498E-05 | 0 | 0 | 0 |
| 13 | 1.3783 | -1.0951E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.65 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
