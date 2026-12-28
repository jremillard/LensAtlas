# Camera lens, 10 elements, 47 mm, f/1.87

- lens: US9491348B2/example-11
- source: US9491348B2
- example: Example 11, TABLE-US-00031 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 47
- f_number: 1.87
- half_field_deg: 24.98
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 10
elements and 4 aspheric surfaces. The focal length is 47 mm at f/1.87, with a half field of 24.98
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.182 | 2.05 | 1.910822 / 35.3 | element 1 |
| 2 | -29.059 | 1 | 1.59551 / 39.2 | element 2 |
| 3 | 43.897 | 0.5 | air |  |
| 4 | 41.748 | 2.23 | 1.768015 / 49.2 | element 3 |
| 5 | 223.214 | 2.73 | air | asphere |
| 6 | infinity | 1 | air | stop |
| 7 | 51.458 | 1 | 1.7552 / 27.5 | element 4 |
| 8 | 24.432 | 9.2 | 1.8042 / 46.5 | element 5 |
| 9 | -49.853 | 1 | air |  |
| 10 | 54.661 | 1 | 1.487489 / 70.4 | element 6, asphere |
| 11 | 20.856 | 9.56 | air | asphere |
| 12 | 45.758 | 7.55 | 1.618806 / 63.9 | element 7 |
| 13 | -34.021 | 0 | air | asphere |
| 14 | 154.168 | 4.51 | 1.68893 / 31.2 | element 8 |
| 15 | 29.847 | 12.61 | air |  |
| 16 | -24.433 | 1 | 1.56732 / 42.8 | element 9 |
| 17 | -114.643 | 2.04 | 1.735001 / 49.8 | element 10 |
| 18 | -60.366 | 11.5 | air |  |
| 19 | infinity | 2 | 1.516798 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.36704E-05 | 9.88283E-09 | -1.06398E-12 | 2.74019E-14 |
| 10 | 0 | -1.16882E-05 | -1.51685E-09 | 0 | 0 |
| 11 | 0 | -9.51295E-06 | -1.97798E-08 | 3.17626E-11 | -1.92687E-13 |
| 13 | 0 | 4.5348E-06 | -7.49023E-09 | 5.17261E-11 | -1.10212E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 47 | mm | 0.188 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
