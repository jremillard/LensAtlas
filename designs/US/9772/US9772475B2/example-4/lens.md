# Miniature camera lens, 7 elements, 6.37 mm, f/2.1

- lens: US9772475B2/example-4
- source: US9772475B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.37
- f_number: 2.1
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.37 mm at f/2.1, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.767 | 0.626 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -54.068 | 0.08 | air | stop, asphere |
| 3 | -11.579 | 0.254 | 1.6355 / 23.9 | element 2, asphere |
| 4 | -33.982 | 0.03 | air | asphere |
| 5 | 13.11 | 0.578 | 1.5346 / 56.1 | element 3, asphere |
| 6 | -34.097 | 1.08 | air | asphere |
| 7 | -2.595 | 0.531 | 1.6355 / 23.9 | element 4, asphere |
| 8 | -5.34 | 0.071 | air | asphere |
| 9 | 8.461 | 0.67 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 20.39 | 0.396 | air | asphere |
| 11 | 3.908 | 0.726 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -53.272 | 0.892 | air | asphere |
| 13 | -100.605 | 0.96 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 3.071 | 0.45 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.616 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.25E-03 | -4.217E-03 | -1.604E-04 | 1.137E-04 | -9.526E-05 | -2.606E-05 | 1.481E-05 |
| 2 | 0 | 1.2E-02 | -4.517E-02 | 2.779E-02 | -8.608E-03 | 1.105E-03 | 3.494E-05 | -1.162E-05 |
| 3 | 0 | 5.142E-02 | -6.318E-02 | 3.517E-02 | -1.13E-02 | 1.884E-03 | -2.973E-05 | -2.281E-05 |
| 4 | 0 | 5.179E-02 | -4.356E-02 | 1.625E-02 | -3.173E-03 | 3.828E-06 | 1.945E-04 | -3.704E-05 |
| 5 | 0 | 1.451E-02 | -1.389E-02 | 7.26E-03 | -1.099E-03 | 1.207E-04 | -3.821E-05 | 4.104E-06 |
| 6 | 0 | -1.623E-02 | 3.82E-03 | 1.098E-03 | -4.868E-04 | 5.218E-05 | -1.199E-06 | 3.269E-09 |
| 7 | 0 | -1.079E-02 | 4.811E-03 | 2.115E-03 | -3.571E-04 | -1.688E-04 | 9.883E-06 | 6.453E-06 |
| 8 | 0 | -2.524E-02 | 9.124E-03 | -5.58E-04 | 2.475E-04 | -1.174E-04 | 9.584E-06 | 1.122E-06 |
| 9 | 0 | -1.863E-02 | 1.062E-05 | -2.786E-04 | -4.143E-06 | -1.028E-05 | 1.506E-06 | -6.955E-07 |
| 10 | 0 | -1.545E-02 | -3.165E-03 | 1.732E-04 | 1.233E-05 | -1.601E-06 | -1.334E-06 | -3.675E-09 |
| 11 | 0 | -1.712E-02 | 7.142E-05 | -2.383E-04 | -2.02E-05 | 4.869E-06 | 2.348E-07 | -5.874E-08 |
| 12 | 0 | 5.335E-03 | -2.69E-03 | 1.764E-04 | -1.881E-06 | -8.073E-08 | -4.802E-09 | 1.438E-09 |
| 13 | 0 | -4.503E-02 | 4.602E-03 | -4.544E-05 | -5.327E-06 | -3.29E-07 | -5.447E-09 | 1.87E-09 |
| 14 | -6.853 | -1.842E-02 | 2.24E-03 | -1.57E-04 | 4.092E-06 | 1.001E-07 | -7.956E-09 | 1.096E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.37 | mm | 0.0255 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.613 | mm | 0.0529 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -27.758 | mm | 0.222 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.789 | mm | 0.142 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.588 | mm | 0.0687 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.534 | mm | 0.212 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.842 | mm | 0.0547 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.556 | mm | 0.0444 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 4.71 | mm | 0.0942 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 5.13588): the printed height may be that of the image sensor,
  or a rounded field angle.
