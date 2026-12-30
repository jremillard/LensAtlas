# Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.82

- lens: US7227697B2/example-4
- source: US7227697B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 10.8
- f_number: 2.8 to 4.82
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and electronics
incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length is 3.6 to 10.8
mm at f/2.8 to 4.82, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 2.8 | 3 | 4.67 | 0.32 | 0.8 | 0.55509 |
| 2 | 6.235 | 3.76 | not given | 2.29 | 0.44 | 3.07 | 0.428552 |
| 3 | 10.8 | 4.82 | not given | 0.22 | 0.92 | 4.66 | 0.437143 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.033 | 0.5 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 6.342 | d2 | air | asphere |
| 3 | infinity | -0.02 | air | stop |
| 4 | 2.148 | 1.43 | 1.52542 / 55.78 | element 2, asphere |
| 5 | -2.989 | d5 | air | asphere |
| 6 | 6.27 | 0.5 | 1.84666 / 23.78 | element 3 |
| 7 | 1.851 | d7 | air | asphere |
| 8 | -8.613 | 1.13 | 1.52542 / 55.78 | element 4 |
| 9 | -3.368 | 2.52 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.69641E-03 | 2.35992E-04 | -2.52963E-05 |
| 2 | 0 | 2.09681E-03 | 8.85379E-04 | 4.65698E-05 |
| 4 | -1.264 | -2.99871E-03 | 8.56382E-04 | -2.45981E-03 |
| 5 | 0 | 2.32834E-02 | -9.13667E-03 | 9.53145E-05 |
| 7 | -0.733 | 3.8736E-04 | 2.27818E-02 | -5.56995E-03 |
| 9 | -2.574 | -5.23761E-03 | -5.27217E-04 | 3.23103E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 6.235 | mm | 0.0249 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 10.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
