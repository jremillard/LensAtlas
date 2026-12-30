# Zoom lens, 5 elements, 4.749 to 12.942 mm, f/4.02 to 7.1

- lens: US8472125B2/example-11
- source: US8472125B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.749 to 12.942
- f_number: 4.02 to 7.1
- half_field_deg: 37.4 to 15.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 5 elements and 8 aspheric surfaces. The focal length is 4.749 to
12.942 mm at f/4.02 to 7.1, with a half field of 37.4 to 15.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.749 | 4.019 | 37.4 | 7.272 | 2.098 | 1.336 |
| 2 | 9.215 | 5.702 | 21.507 | 2.117 | 2.958 | 5.624 |
| 3 | 12.942 | 7.1 | 15.678 | 0.608 | 1.024 | 9.011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1406 | 0.8 | 1.85 / 40.03 | element 1 |
| 2 | 4.8437 | d2 | air |  |
| 3 | 3.9385 | 1.5655 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 21.9017 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.1411 | 1.0187 | 1.55989 / 43.15 | element 3, asphere |
| 7 | 6.3667 | 0.8591 | air | asphere |
| 8 | 126.891 | 0.6 | 1.7985 / 22.59 | element 4, asphere |
| 9 | 2.4313 | 1.4168 | air | asphere |
| 10 | 14.0519 | 2.2338 | 1.62913 / 57.13 | element 5, asphere |
| 11 | -5.7438 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.16013E-03 | 1.1863E-03 | -1.79126E-04 | 2.95581E-05 |
| 4 | 0 | -3.08874E-03 | 2.35627E-03 | -3.53501E-04 | 6.77048E-05 |
| 6 | 0 | 8.88847E-04 | 5.2171E-04 | -7.36543E-04 | 1.27051E-05 |
| 7 | 0 | 7.23018E-03 | -4.51061E-03 | -5.7341E-03 | 5.57955E-04 |
| 8 | 0 | -2.3024E-02 | -1.51543E-02 | -9.17182E-03 | -2.64712E-03 |
| 9 | 0 | -6.7839E-03 | -1.36949E-02 | -2.08024E-03 | 1.75925E-03 |
| 10 | 0 | 1.1284E-03 | -1.66988E-04 | 8.44998E-05 | -5.28425E-06 |
| 11 | 0 | -2.97572E-03 | 2.92814E-04 | -6.99552E-05 | 1.28303E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.749 | mm | 0.019 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.064 | mm | 0.00826 | printed | lens table of Example 11 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.4 deg, position 1 | 3.45 | mm | 0.069 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 9.215 | mm | 0.0369 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 12.942 | mm | 0.0518 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Edge of the field: with the printed aspheric terms the image is blurred at the edge at every
  position (at 37.4 degrees the chief ray does not reach the image) and the image height is 3.52 to
  3.64 mm instead of the printed 3.45 mm. One of the terms is probably misprinted. No single sign or
  power of ten puts it right, so the numbers stay as printed.
