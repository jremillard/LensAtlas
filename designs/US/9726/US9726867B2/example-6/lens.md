# Wide-angle lens, 10 elements, 4.29 mm, f/1.6

- lens: US9726867B2/example-6
- source: US9726867B2
- example: Example 6, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.29
- f_number: 1.6
- half_field_deg: 69.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 4.29 mm at
f/1.6, with a half field of 69.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.1682 | 1.2557 | 1.58313 / 59.38 | element 1 |
| 2 | 11.9367 | 8.0002 | air |  |
| 3 | -40.9507 | 1.1 | 1.62041 / 60.29 | element 2 |
| 4 | 15.9873 | 5.3628 | air |  |
| 5 | -239.6179 | 3.6342 | 1.59522 / 67.74 | element 3 |
| 6 | 14.2196 | 4.8016 | 1.7495 / 35.28 | element 4 |
| 7 | -31.3549 | 0.4611 | air |  |
| 8 | -21.2945 | 0.7999 | 1.717 / 47.92 | element 5 |
| 9 | -255.3739 | 13.8605 | air |  |
| 10 | infinity | 8.7193 | air | stop |
| 11 | 13.8831 | 3.042 | 1.497 / 81.61 | element 6, asphere |
| 12 | -651.6013 | 0.6998 | air | asphere |
| 13 | 87.6872 | 0.7099 | 1.48749 / 70.23 | element 7 |
| 14 | 9 | 6.2592 | 1.497 / 81.54 | element 8 |
| 15 | -15.2321 | 0.1002 | air |  |
| 16 | 27.6832 | 0.7099 | 1.801 / 34.97 | element 9 |
| 17 | 8.3511 | 5.0001 | 1.497 / 81.54 | element 10 |
| 18 | -55.9069 | 7.1084 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 5.8366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.7030831 | -2.0500246E-05 | -6.2226932E-05 | 1.6766528E-05 | -2.2520806E-06 | 6.2580122E-08 | 7.7127363E-09 | -8.9400754E-10 |
| 12 | -25.199601 | 2.0792829E-04 | -6.8472439E-05 | 1.6969096E-05 | -1.4947657E-06 | -1.0046894E-07 | 1.8371151E-08 | -8.1008144E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
