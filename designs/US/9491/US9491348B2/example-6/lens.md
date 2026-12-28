# Camera lens, 10 elements, 46.35 mm, f/1.85

- lens: US9491348B2/example-6
- source: US9491348B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.35
- f_number: 1.85
- half_field_deg: 25.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 10
elements and 4 aspheric surfaces. The focal length is 46.35 mm at f/1.85, with a half field of 25.29
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2222.85 | 1 | 1.7433 / 49.3 | element 1, asphere |
| 2 | 75.242 | 3.58 | air |  |
| 3 | -41.57 | 1.43 | 1.75211 / 25 | element 2 |
| 4 | 76.896 | 4.79 | 1.910822 / 35.3 | element 3 |
| 5 | -41.793 | 0.1 | air |  |
| 6 | 42.193 | 1 | 1.6727 / 32.2 | element 4 |
| 7 | 25.731 | 6.75 | 1.72903 / 54 | element 5 |
| 8 | -84.678 | 1 | air | asphere |
| 9 | infinity | 3.5 | air | stop |
| 10 | 1136.621 | 1 | 1.496997 / 81.6 | element 6 |
| 11 | 20.997 | 15.76 | air |  |
| 12 | 59.669 | 5 | 1.72903 / 54 | element 7, asphere |
| 13 | -41.511 | 1.92 | air | asphere |
| 14 | 33.735 | 5 | 2.001 / 29.1 | element 8 |
| 15 | 25.035 | 4.85 | air |  |
| 16 | -59.23 | 1 | 1.69895 / 30.1 | element 9 |
| 17 | 34.704 | 4.83 | 1.496997 / 81.6 | element 10 |
| 18 | -108.47 | 13.89 | air |  |
| 19 | infinity | 2 | 1.516798 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.27634E-05 | -6.19379E-09 | 6.59861E-12 | 2.8E-14 |
| 8 | 0 | -3.06369E-06 | 5.58394E-09 | 4.37443E-12 | -7.35666E-15 |
| 12 | 0 | -3.42776E-06 | -1.06471E-08 | 5.8291E-11 | -2.19697E-13 |
| 13 | 0 | 9.80429E-07 | -2.22406E-08 | 1.06206E-10 | -3.39691E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.35 | mm | 0.185 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
