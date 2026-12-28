# Camera lens, 8 elements, 75.907 mm, f/1.48

- lens: US12782696B2/example-2
- source: US12782696B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.907
- f_number: 1.48
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Optical system, imaging device, and moving body".
It has 8 elements and 2 aspheric surfaces. The focal length is 75.907 mm at f/1.48, with a half
field of 16.1 degrees.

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
- Half field: 16.098 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.917 | 8.4 | 1.90109 / 42.85 | element 1 |
| 2 | 605.0464 | 0.626 | air |  |
| 3 | 57.7434 | 5.238 | 1.75002 / 58.39 | element 2 |
| 4 | 123.4468 | 6.739 | air |  |
| 5 | -911.579 | 1.8 | 1.84666 / 23.78 | element 3 |
| 6 | 41.5245 | 9.001 | air |  |
| 7 | infinity | 2.508 | air | stop |
| 8 | 57.6803 | 5.163 | 1.8042 / 46.5 | element 4 |
| 9 | 8704.3538 | 3.684 | air |  |
| 10 | -941.887 | 1.297 | 1.48749 / 70.44 | element 5 |
| 11 | 35.8899 | 20.137 | air | asphere |
| 12 | infinity | 4.57 | air |  |
| 13 | 66.3026 | 14.412 | 1.9968 / 42.77 | element 6 |
| 14 | -40.6808 | 1.7 | 1.5927 / 35.45 | element 7 |
| 15 | -97.2186 | 4.313 | air |  |
| 16 | -42.8945 | 1.85 | 1.84666 / 23.78 | element 8, asphere |
| 17 | -197.4151 | 18.619 | air |  |
| 18 | infinity | 2.5 | 1.51633 / 64.15 |  |
| 19 | infinity | 1.025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.24697E-07 | -3.57689E-09 | 1.79819E-11 | -2.44845E-14 |
| 16 | 0 | -5.10314E-07 | 6.84468E-09 | -1.48313E-11 | 1.23711E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75.907 | mm | 0.304 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.268 | mm | 0.0851 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.098 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
