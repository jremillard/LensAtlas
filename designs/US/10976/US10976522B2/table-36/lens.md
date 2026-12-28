# Wide-angle lens, 5 elements, 8 mm, f/2.81

- lens: US10976522B2/table-36
- source: US10976522B2
- example: Table 36, TABLE-US-00036 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 2.81
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 5 elements
and 8 aspheric surfaces. The focal length is 8 mm at f/2.81, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.271 | 2.94 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 5.286 | 2.873 | air | asphere |
| 3 | 17.931 | 4.159 | 1.68893 / 31.2 | element 2, asphere |
| 4 | 5.419 | 4.698 | air | asphere |
| 5 | infinity | 0.104 | air | stop |
| 6 | 6.102 | 2.602 | 1.55332 / 71.7 | element 3, asphere |
| 7 | -4.635 | 1.136 | air | asphere |
| 8 | 27.809 | 0.7 | 1.80809 / 22.8 | element 4 |
| 9 | 6.028 | 0.165 | air |  |
| 10 | 7.994 | 2.338 | 1.55332 / 71.7 | element 5, asphere |
| 11 | -9.188 | 2.328 | air | asphere |
| 12 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.64797E-03 | 6.31639E-04 | -6.7079E-06 | -1.86775E-06 | 8.16489E-08 | -1.64775E-09 | 1.12765E-11 |
| 2 | -1 | -4.95585E-03 | 1.83934E-03 | 7.81713E-05 | -1.58449E-05 | 1.39356E-06 | -5.28451E-08 | 7.06666E-10 |
| 3 | -1 | 0 | 2.14392E-03 | -3.3426E-05 | -4.55573E-07 | 1.59491E-08 | 0 | 0 |
| 4 | -1 | 0 | 1.5332E-03 | -4.69685E-04 | 3.39062E-05 | -7.69176E-07 | 0 | 0 |
| 6 | 0 | 0 | -3.55892E-03 | 5.13818E-05 | -1.10728E-04 | 0 | 0 | 0 |
| 7 | 0 | 0 | 2.91219E-03 | -3.63311E-05 | -6.0434E-05 | 0 | 0 | 0 |
| 10 | 0 | 0 | -8.35728E-05 | 1.01615E-03 | -2.91007E-04 | 3.73162E-05 | -1.94978E-06 | 0 |
| 11 | 0 | 0 | -1.66114E-02 | 3.83103E-03 | -5.59721E-04 | 4.75497E-05 | -1.73329E-06 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | 1.07069E-13 | -1.44916E-15 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
