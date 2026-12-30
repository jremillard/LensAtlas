# Zoom lens, 11 elements, 6.455 to 73 mm, f/2.9 to 4.9

- lens: US7492526B2/example-4
- source: US7492526B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.455 to 73
- f_number: 2.9 to 4.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens, optical apparatus using
the same, and method for varying focal length". It has 11 elements and 2 aspheric surfaces. The
focal length is 6.455 to 73 mm at f/2.9 to 4.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45456 | 2.9 | not given | 1.2377 | 22.34738 | 4.27526 | 4.00252 | 2.865026 |
| 2 | 35 | not given | not given | 27.99786 | 6.37073 | 8.94103 | 7.21263 | 2.864922 |
| 3 | 73 | 4.9 | not given | 32.49665 | 1.6704 | 22.08945 | 2.29346 | 2.864662 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.3206 | 1.3 | 1.90366 / 31.31 | element 1 |
| 2 | 43.5184 | 4.3 | 1.49782 / 82.56 | element 2 |
| 3 | -85.8885 | 0.1 | air |  |
| 4 | 34.4697 | 3.4 | 1.748099 / 52.3 | element 3 |
| 5 | 137.5473 | d5 | air |  |
| 6 | -419.865 | 1 | 1.883 / 40.77 | element 4 |
| 7 | 6.6692 | 2.7 | air | asphere |
| 8 | -13.7456 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 741.6137 | 0.2 | air |  |
| 10 | 21.2415 | 2 | 1.84666 / 23.82 | element 6 |
| 11 | -27.5161 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 12.9073 | 2 | 1.58313 / 59.56 | element 7, asphere |
| 14 | -57.0734 | 0.1 | air |  |
| 15 | 6.2516 | 3.4 | 1.456 / 91.2 | element 8 |
| 16 | -24.9367 | 0.6 | air |  |
| 17 | -24.0879 | 1 | 1.90265 / 35.71 | element 9 |
| 18 | 6.0664 | 1 | air |  |
| 19 | 36.9859 | 2 | 1.603001 / 65.42 | element 10 |
| 20 | -15.2842 | d20 | air |  |
| 21 | 12.543 | 1.7 | 1.49782 / 82.56 | element 11 |
| 22 | 49.9643 | d22 | air |  |
| 23 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.2191 | 5.3762E-07 | -1.9516E-08 |
| 13 | -1.3875 | -3.9658E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45456 | mm | 0.0258 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 73 | mm | 0.292 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
