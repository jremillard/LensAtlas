# Zoom lens, 16 elements, 1 mm, f/1.86

- lens: US8804243B2/embodiment-5
- source: US8804243B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 13 aspheric surfaces. The focal length is 1 mm at f/1.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.5634 | 0.23 | 1.91082 / 35.3 | element 1 |
| 2 | 8.2093 | 0.024 | 1.5342 / 41.7 | element 2 |
| 3 | 8.6589 | 0.531 | air | asphere |
| 4 | 19.0651 | 0.53 | 1.618 / 63.4 | element 3 |
| 5 | -31.858 | 0.036 | air |  |
| 6 | 45.3376 | 0.222 | 1.84666 / 23.8 | element 4 |
| 7 | 7.3101 | 0.933 | 1.72916 / 54.7 | element 5 |
| 8 | -14.5162 | 0.036 | air |  |
| 9 | 6.3803 | 0.759 | 1.883 / 40.8 | element 6 |
| 10 | -35.0094 | 0.169 | air |  |
| 11 | -9.6674 | 0.169 | 1.88202 / 37.2 | element 7, asphere |
| 12 | 2.0847 | 0.48913 | air | asphere |
| 13 | -2.4591 | 0.109 | 1.788 / 47.5 | element 8 |
| 14 | 2.8608 | 0.399 | 2.0017 / 19.3 | element 9 |
| 15 | -15.2541 | 4.29 | air | asphere |
| 16 | infinity | 0.382 | air | stop |
| 17 | 3.0513 | 0.633 | 1.88202 / 37.2 | element 10, asphere |
| 18 | -7.6178 | 0.18119 | air | asphere |
| 19 | 3.6461 | 0.559 | 1.48749 / 70.4 | element 11 |
| 20 | -5.4146 | 0.109 | 2.0006 / 25.5 | element 12 |
| 21 | 2.7157 | 1.388 | air |  |
| 22 | 2.3905 | 0.669 | 1.55332 / 71.7 | element 13, asphere |
| 23 | -3.365 | 0.411 | air | asphere |
| 24 | -2.8626 | 0.169 | 1.88202 / 37.2 | element 14, asphere |
| 25 | 2.7252 | 0.42326 | air | asphere |
| 26 | 2.1268 | 1.081 | 1.59201 / 67 | element 15, asphere |
| 27 | -2.7003 | 0.49628 | air | asphere |
| 28 | -20.6245 | 0.393 | 1.68893 / 31.2 | element 16 |
| 29 | -5.037 | 0.6033 | air | asphere |
| 30 | infinity | 0.408 | 1.5168 / 64.2 |  |
| 31 | infinity | 0.193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.12421E-04 | 1.27782E-05 | -2.63271E-06 | 2.20605E-07 |
| 11 | 0 | 3.27428E-02 | -1.06953E-02 | 1.53569E-03 | 0 |
| 12 | 0 | 2.95087E-02 | 6.62079E-03 | 7.73681E-03 | -4.12861E-03 |
| 15 | 0 | 1.055E-03 | -5.1996E-03 | 3.7117E-03 | -1.61702E-04 |
| 17 | 0 | -9.04898E-03 | 5.04725E-04 | 0 | 0 |
| 18 | 0 | -4.49498E-03 | 2.19784E-03 | -3.15141E-04 | 2.56765E-05 |
| 22 | 0 | -2.06794E-02 | 8.50045E-03 | -7.43788E-03 | 4.31314E-03 |
| 23 | 0 | 1.14149E-02 | 2.85778E-03 | -5.71701E-03 | 4.40243E-03 |
| 24 | 0 | 9.38224E-03 | 2.78041E-02 | -1.73924E-02 | 5.83517E-03 |
| 25 | 0 | -4.04338E-02 | 3.97019E-02 | -2.1234E-02 | 7.32049E-03 |
| 26 | 0 | -2.44745E-02 | 8.37892E-04 | -1.57344E-03 | -6.34599E-04 |
| 27 | 0 | 2.58151E-02 | -2.62882E-03 | -2.10872E-03 | -1.39325E-04 |
| 29 | 0 | 5.07684E-02 | -9.47983E-03 | 8.02871E-03 | -3.49488E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 15, 21, 23 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
