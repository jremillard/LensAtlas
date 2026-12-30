# Miniature camera lens, 4 elements, 4.657 mm, f/2.83

- lens: US8116014B2/example-2
- source: US8116014B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.657
- f_number: 2.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens, camera module, and
imaging apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 4.657 mm at
f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.83 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 11, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.705 | 0.791 | 1.510 / 56.5 | element 1, asphere |
| 2 | -9.858 | 0.09 | air | asphere |
| 3 | -2000.000 | 0.485 | 1.614 / 25.5 | element 2, asphere |
| 4 | 2.986 | 0.849 | air | asphere |
| 5 | -7.516 | 0.813 | 1.531 / 55.4 | element 3, asphere |
| 6 | -1.848 | 0.465 | air | asphere |
| 7 | -14.901 | 0.475 | 1.510 / 56.5 | element 4, asphere |
| 8 | 1.886 | 0 | air | asphere |
| 9 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 10 | infinity | 0.907928 | air |  |
| 11 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.4116 | 9.9E-03 | 1.09E-02 | 1.462E-02 | -1.412E-02 | 8.967E-02 | -9.587E-02 | 5.602E-03 | 2.426E-02 |
| 2 | -1 | 2.339E-02 | 2.099E-02 | 4.303E-02 | -3.106E-02 | 3.492E-02 | -5.519E-02 | 5.97E-02 | -3.311E-02 |
| 3 | -46.37 | 1.551E-02 | 7.732E-02 | -6.71E-02 | 7.834E-02 | -8.522E-02 | -2.303E-02 | 1.698E-01 | -1.117E-01 |
| 4 | 3.619 | 4.012E-02 | -8.827E-02 | 2.064E-01 | -1.448E-01 | -6.293E-02 | 5.555E-02 | 9.371E-02 | -6.009E-02 |
| 5 | -0.014 | -1.677E-02 | -1.415E-02 | -2.33E-02 | 5.005E-02 | -1.408E-02 | -2.553E-02 | 9.985E-03 | -3.206E-04 |
| 6 | -11.91 | -1.314E-01 | -5.879E-02 | 6.573E-02 | -6.06E-04 | -5.58E-03 | -1.344E-03 | 2.911E-03 | 6.023E-05 |
| 7 | 2.069 | -2.355E-01 | 2.365E-02 | -6.57E-03 | 1.142E-02 | 1.026E-02 | -1.605E-03 | -8.718E-04 | -8.849E-05 |
| 8 | -10.99 | -1.35E-01 | 5.42E-02 | -4.593E-02 | 2.959E-02 | -1.126E-02 | 9.974E-04 | 7.736E-04 | -2.348E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.657 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.705 for the last distance. There the rays do not meet: they come together
  0.9079 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
