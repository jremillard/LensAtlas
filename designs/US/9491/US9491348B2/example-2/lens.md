# Camera lens, 8 elements, 52.18 mm, f/1.85

- lens: US9491348B2/example-2
- source: US9491348B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 52.18
- f_number: 1.85
- half_field_deg: 22.81
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 5 aspheric surfaces. The focal length is 52.18 mm at f/1.85, with a half field of 22.81
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.053 | 3.08 | 1.58144 / 40.9 | element 1 |
| 2 | 37.418 | 8.02 | 1.72916 / 54.7 | element 2 |
| 3 | -55.49 | 0.4 | air |  |
| 4 | 35.214 | 1.8 | 1.74077 / 27.8 | element 3 |
| 5 | 22.739 | 5.52 | 1.772501 / 49.5 | element 4 |
| 6 | 163.86 | 3.5 | air | asphere |
| 7 | infinity | 3.2 | air | stop |
| 8 | 170.589 | 1 | 1.487489 / 70.4 | element 5, asphere |
| 9 | 20.602 | 11.44 | air | asphere |
| 10 | 55.812 | 4.57 | 1.58313 / 59.5 | element 6, asphere |
| 11 | 49.021 | 0.77 | air | asphere |
| 12 | 45.288 | 10 | 1.696802 / 55.5 | element 7 |
| 13 | -47.014 | 10.03 | air |  |
| 14 | -18.854 | 1.2 | 1.846663 / 23.8 | element 8 |
| 15 | -35.051 | 11.68 | air |  |
| 16 | infinity | 2 | 1.516798 / 64.2 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.08908E-06 | -7.87859E-09 | 4.37616E-11 | -7.3833E-14 |
| 8 | 0 | -1.9738E-05 | 9.69186E-08 | -2.52021E-10 | 0 |
| 9 | 0 | -2.21576E-05 | 8.729E-08 | -1.03567E-10 | -9.12021E-13 |
| 10 | 0 | -5.38071E-06 | -2.91411E-08 | 2.33914E-10 | -1.23731E-12 |
| 11 | 0 | -1.58052E-05 | -3.81825E-08 | 1.59168E-10 | -9.0496E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52.18 | mm | 0.209 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
