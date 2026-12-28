# Camera lens, 9 elements, 53.54 mm, f/1.88

- lens: US9491348B2/example-9
- source: US9491348B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.54
- f_number: 1.88
- half_field_deg: 21.92
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 53.54 mm at f/1.88, with a half field of 21.92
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
- Half field: 21.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.573 | 2.07 | 1.64769 / 33.8 | element 1 |
| 2 | 43.604 | 9.46 | 1.8042 / 46.5 | element 2 |
| 3 | -60.717 | 0.3 | air |  |
| 4 | 33.327 | 1 | 1.69895 / 30.1 | element 3 |
| 5 | 18.167 | 7.84 | 1.772501 / 49.5 | element 4 |
| 6 | 114.039 | 1.65 | air | asphere |
| 7 | -3178.208 | 1 | 1.497103 / 81.6 | element 5 |
| 8 | 22.185 | 9.09 | air | asphere |
| 9 | infinity | 6.5 | air | stop |
| 10 | 54.219 | 7 | 1.851348 / 40.1 | element 6, asphere |
| 11 | -33.794 | 0.1 | air | asphere |
| 12 | -48.908 | 2 | 1.487489 / 70.4 | element 7 |
| 13 | 35.179 | 7 | air |  |
| 14 | 387.823 | 7 | 1.603111 / 60.7 | element 8 |
| 15 | -18 | 1 | 1.75211 / 25 | element 9 |
| 16 | -207.854 | 18.48 | air |  |
| 17 | infinity | 2 | 1.516798 / 64.2 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.81455E-06 | -8.44455E-09 | 5.44666E-11 | -9.43732E-14 |
| 8 | 0 | -7.96957E-07 | 2.48848E-08 | -9.57745E-11 | 5.76286E-13 |
| 10 | 0 | -8.27955E-08 | -4.59458E-10 | 5.58081E-12 | 4.43279E-13 |
| 11 | 0 | 4.11916E-06 | -3.79124E-09 | 6.73757E-13 | 4.57711E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.54 | mm | 0.214 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
