# Wide-angle lens, 5 elements, 0.66 mm, f/2.08

- lens: US10107993B2/example-4
- source: US10107993B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.66
- f_number: 2.08
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 5 elements and 6 aspheric surfaces. The focal length is 0.66 mm at
f/2.08, with a half field of 110 degrees.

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
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.954 | 0.9 | 1.95375 / 32.32 | element 1 |
| 2 | 3.918 | 3.5 | air |  |
| 3 | 40.928 | 1.85 | 1.5255 / 55.2 | element 2, asphere |
| 4 | 1.425 | 1.55 | air | asphere |
| 5 | 5.713 | 2.38 | 1.61441 / 25.11 | element 3, asphere |
| 6 | -4.529 | 2.36 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 3.045 | 1.77 | 1.5255 / 55.2 | element 4, asphere |
| 9 | -0.98 | 0.2 | air | asphere |
| 10 | -1.619 | 0.9 | 1.61441 / 25.11 | element 5 |
| 11 | -5.056 | 0.7 | air |  |
| 12 | infinity | 0.4 | 1.54429 / 69.85 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.36409E-02 | -2.04312E-03 | 1.14184E-04 | -2.4E-06 |
| 4 | -0.797 | 9.92391E-03 | -8.90064E-03 | 1.1138E-03 | -6.56583E-05 |
| 5 | 0 | 6.66084E-03 | 9.36028E-04 | -1.01318E-04 | 0 |
| 6 | 0 | 1.23106E-02 | -7.37941E-04 | 2.55699E-05 | 0 |
| 8 | 0 | -5.55503E-02 | -7.88071E-03 | -4.02901E-02 | 0 |
| 9 | -0.623 | 9.79481E-02 | -1.29617E-02 | -7.49687E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.66 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1.962 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
