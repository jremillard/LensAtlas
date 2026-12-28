# Camera lens, 5 elements, 5.46 mm, f/2.06

- lens: US10983308B2/example-10
- source: US10983308B2
- example: Numerical Example 10, TABLE-US-00037 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 2.06
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging lens
system and camera". It has 5 elements and 4 aspheric surfaces. The focal length is 5.46 mm at
f/2.06, with a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7951 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1 | 1.587 / 59.6 | element 1, asphere |
| 2 | 5.1317 | 6.0139 | air | asphere |
| 3 | infinity | 0.2748 | air | stop |
| 4 | -1000 | 3.5 | 1.55332 / 71.7 | element 2, asphere |
| 5 | -4.3378 | 0.9757 | air | asphere |
| 6 | -90.7972 | 0.7 | 1.84666 / 23.8 | element 3 |
| 7 | 16.6306 | 0.3 | air |  |
| 8 | 13.0829 | 3 | 1.61997 / 63.8 | element 4 |
| 9 | -7.6425 | 3.7354 | air |  |
| 10 | -5.4473 | 0.7 | 1.94595 / 18 | element 5 |
| 11 | -10.047 | 2.9001 | air |  |
| 12 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.94416E-03 | -4.3011E-04 | 3.84448E-05 | -2.45366E-06 | 9.92399E-08 | -2.21634E-09 | 2.03759E-11 |
| 2 | -0.250448 | 5.81151E-03 | -4.46997E-04 | 3.07892E-05 | 4.87662E-06 | -1.30472E-06 | 1.16539E-07 | -3.69489E-09 |
| 4 | 0 | -3.77028E-03 | 9.786E-05 | -1.41468E-04 | 3.24402E-05 | -3.88823E-06 | 1.26596E-07 | 3.12906E-09 |
| 5 | -1.56954 | -1.75279E-03 | -3.23482E-04 | 1.03796E-04 | -2.25274E-05 | 2.64435E-06 | -1.63109E-07 | 4.04899E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | TABLE-US-00037 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.45 | mm | 0.0138 | printed | TABLE-US-00037 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.7951 deg | 3.9188 | mm | 0.0784 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
