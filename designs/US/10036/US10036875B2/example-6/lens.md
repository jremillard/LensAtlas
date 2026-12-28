# Wide-angle lens, 5 elements, 1.64 mm, f/2.4

- lens: US10036875B2/example-6
- source: US10036875B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.64
- f_number: 2.4
- half_field_deg: 50.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Wide-angle imaging lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 1.64 mm at f/2.4, with a half field of
50.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2989 | 0.3215 | 1.54 / 56.1 | element 1, asphere |
| 2 | -2.483 | 0.0531 | air | asphere |
| 3 | 0.7789 | 0.2636 | 1.64 / 23.3 | element 2, asphere |
| 4 | 0.8569 | 0.1709 | air | asphere |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | 3.561 | 0.4656 | 1.54 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.8703 | 0.5722 | air | 6 in the patent, asphere |
| 8 | -0.3025 | 0.21 | 1.64 / 23.3 | 7 in the patent, element 4, asphere |
| 9 | -0.4816 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.412 | 0.6696 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -16.5397 | 0.24 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.1255 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.2218 | 2.5083E-01 | -2.3331E-01 | 1.575E-01 | -3.9461E-02 | -2.8139E-03 | -1.7452E-03 | 2.5934E-03 |
| 2 | 0 | 6.0009E-01 | -9.7681E-01 | 1.1545E+00 | -5.6688E-01 | -3.9494E-02 | 2.597E-02 | 8.1483E-02 |
| 3 | -3.3792 | -3.7003E-02 | 3.6123E-01 | -1.0351E+01 | 3.3232E+01 | -3.5384E+01 | 1.9164E+00 | -2.8148E-06 |
| 4 | -1.6601 | -2.4516E-01 | 2.0581E+00 | -1.3966E+01 | 6.9647E+01 | 1.4878E-08 | 3.2268E-10 | 3.4509E-11 |
| 6 | 0 | -9.375E-03 | 1.5002E-01 | -2.9517E+00 | 7.7062E+00 | 4.2422E-08 | 5.8789E-09 | 1.0056E-09 |
| 7 | -4.1503 | -9.4153E-01 | 4.3264E-01 | -1.8191E+00 | -2.1463E+00 | -2.8274E-06 | -1.3005E-06 | -1.6417E-08 |
| 8 | -1.7958 | -2.8277E+00 | 8.898E+00 | -1.5691E+01 | 1.3839E+01 | -8.3534E+00 | 2.6339E-06 | 1.2188E-06 |
| 9 | -1.0211 | -1.8884E-01 | 1.2433E+00 | 5.4653E-02 | -5.5806E-01 | -3.1336E-01 | -1.9299E-01 | 6.1924E-01 |
| 10 | -25.5325 | 1.477E-02 | -1.1684E-01 | 4.9459E-02 | -2.7703E-02 | 8.5817E-03 | 4.9662E-04 | -1.2171E-06 |
| 11 | 19.9082 | 8.5565E-02 | -8.3703E-02 | -1.1333E-02 | 8.2509E-03 | -3.1491E-06 | 1.838E-05 | -1.7119E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.64 | mm | 0.00656 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  focal length, object distance.
- **Doubtful value** `f` (calculated 1.66437): the patent means something else, or the number is
  misprinted.
