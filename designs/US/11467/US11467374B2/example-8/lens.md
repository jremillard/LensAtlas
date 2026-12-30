# Wide-angle lens, 7 elements, 1.237 mm, f/2.06

- lens: US11467374B2/example-8
- source: US11467374B2
- example: Example 8, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.237
- f_number: 2.06
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Fixed
focal length lens system and camera". It has 7 elements and 10 aspheric surfaces. The focal length
is 1.237 mm at f/2.06, with a half field of 53.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.7421 | 0.7873 | 1.8042 / 46.5 | element 1 |
| 2 | 4.8914 | 2.8311 | air |  |
| 3 | 4.776 | 0.7528 | 1.53345 / 55.6 | element 2, asphere |
| 4 | 1.009 | 1.8563 | air | asphere |
| 5 | 6.7539 | 2.5316 | 1.6397 / 23.5 | element 3, asphere |
| 6 | -4.5979 | 0.063 | air | asphere |
| 7 | infinity | 0.6509 | air | stop |
| 8 | 4.3278 | 0.9999 | 1.6397 / 23.5 | element 4, asphere |
| 9 | 0.9568 | 0.005 | 1.56732 / 42.8 | element 5, asphere |
| 10 | 0.9568 | 1.9489 | 1.53345 / 55.6 | element 6, asphere |
| 11 | -8.8333 | 0.1001 | air | asphere |
| 12 | 3.4477 | 1.7619 | 1.55332 / 71.7 | element 7, asphere |
| 13 | -7.9843 | 1.3761 | air | asphere |
| 14 | infinity | 0.75 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.55922E-02 | 1.00313E-03 | -4.03468E-05 | 6.46346E-07 | 0 | 0 | -8.38726E-07 |
| 4 | -0.944427 | 6.79046E-03 | -3.10156E-03 | 1.08518E-03 | -3.02745E-04 | -1.23572E-05 | 7.33385E-06 | -8.38726E-07 |
| 5 | 5.8762 | 5.22192E-04 | 5.42377E-04 | -7.20133E-04 | 0 | 0 | 0 | 3.54291E-06 |
| 6 | -25.9555 | -2.60863E-02 | 9.89917E-03 | -2.75212E-03 | 0 | 0 | 0 | 3.54291E-06 |
| 8 | 0 | -5.52288E-04 | -7.33688E-03 | 4.07958E-03 | -5.80093E-04 | -4.3244E-05 | -2.11347E-05 | 3.54291E-06 |
| 9 | -0.775978 | -6.72479E-02 | -6.1191E-03 | -2.84389E-05 | -3.69123E-04 | 8.41616E-05 | 2.30042E-05 | -1.57856E-05 |
| 10 | -0.775978 | -6.72479E-02 | -6.1191E-03 | -2.84389E-05 | -3.69123E-04 | 8.41616E-05 | 2.30042E-05 | -1.57856E-05 |
| 11 | 15.3266 | -3.30511E-03 | -5.78117E-03 | 5.84613E-03 | -1.4392E-03 | -1.76028E-05 | 9.24499E-05 | -1.37651E-05 |
| 12 | -0.495214 | -1.2227E-02 | 4.19113E-04 | 2.32737E-04 | -2.06449E-05 | 1.43455E-09 | 0 | 0 |
| 13 | 7.31804 | 1.7114E-02 | -4.95215E-03 | 6.19075E-04 | -9.34095E-06 | -1.84779E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2366 | mm | 0.006 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
