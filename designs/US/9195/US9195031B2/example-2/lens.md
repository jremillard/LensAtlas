# Miniature camera lens, 5 elements, 3.8 mm, f/2.29

- lens: US9195031B2/example-2
- source: US9195031B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.29
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.8 mm at f/2.29, with a half field of 37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.254 | air | stop |
| 2 | 1.412 | 0.564 | 1.544 / 55.57 | element 1, asphere |
| 3 | 16.003 | 0.042 | air | asphere |
| 4 | 19.14 | 0.257 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.615 | 0.342 | air | asphere |
| 6 | 5.119 | 0.294 | 1.544 / 55.57 | element 3, asphere |
| 7 | 7.292 | 0.506 | air | asphere |
| 8 | -2.747 | 0.578 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.844 | 0.2 | air | asphere |
| 10 | -12.764 | 0.393 | 1.544 / 55.57 | element 5, asphere |
| 11 | 1.078164 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.767 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.295 | -1.546E-02 | -2.995E-03 | 2.229E-02 | -1.921E-01 | 3.577E-01 | -2.768E-01 |
| 3 | 0 | -3.274E-01 | 1.234E+00 | -2.733E+00 | 4.183E+00 | -4.412E+00 | 1.978E+00 |
| 4 | 0 | -3.997E-01 | 1.729E+00 | -3.935E+00 | 6.156E+00 | -6.307E+00 | 2.824E+00 |
| 5 | -2.182 | -1.213E-01 | 6.981E-01 | -1.244E+00 | 1.659E+00 | -1.415E+00 | 6.238E-01 |
| 6 | 0 | -2.305E-01 | 2.058E-02 | -1.007E-01 | 2.595E-01 | -4.124E-01 | 3.359E-01 |
| 7 | 0 | -1.519E-01 | 7.232E-03 | -1.809E-01 | 3.617E-01 | -3.898E-01 | 1.922E-01 |
| 8 | 0 | 3.251E-03 | -1.78E-02 | 2.966E-02 | -4.67E-02 | 9.443E-03 | 4.124E-03 |
| 9 | -3.451 | -1.105E-01 | 7.627E-02 | -2.973E-02 | 2.637E-02 | -1.313E-02 | 1.99E-03 |
| 10 | 0 | -9.794E-02 | 2.486E-02 | 5.651E-03 | -3.392E-03 | 5.61E-04 | -3.217E-05 |
| 11 | -8.551 | -1.009E-01 | 4.339E-02 | -1.527E-02 | 3.392E-03 | -4.369E-04 | 2.508E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.22 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 1.20697): the table gives 1.207 (consistent with TLA=4.38),
  printed bf=1.22 is off.
