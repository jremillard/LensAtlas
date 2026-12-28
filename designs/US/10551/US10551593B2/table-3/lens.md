# Wide-angle lens, 7 elements, 1.94 mm, f/2

- lens: US10551593B2/table-3
- source: US10551593B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.94
- f_number: 2
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Young Optics Inc. from the patent "Optical lens". It has 7 elements and 8
aspheric surfaces. The focal length is 1.94 mm at f/2, with a half field of 75 degrees.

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
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.197 | 1 | 1.525 / 56.282 | element 1, asphere |
| 2 | 3.378 | 1.754 | air | asphere |
| 3 | -6.312 | 0.55 | 1.525 / 56.282 | element 2, asphere |
| 4 | 16.978 | 0.413 | air | asphere |
| 5 | 4.69 | 1.334 | 1.636 / 23.972 | element 3, asphere |
| 6 | 35.398 | 0.236 | air | asphere |
| 7 | -14.353 | 1.614 | 1.847 / 23.778 | element 4 |
| 8 | -3.719 | 0.3425 | air |  |
| 9 | infinity | 0.3425 | air | stop in the patent, stop |
| 10 | -11.729 | 0.6 | 1.923 / 18.897 | 9 in the patent, element 5 |
| 11 | 3.3 | 2.357 | 1.697 / 55.532 | 10 in the patent, element 6 |
| 12 | -3.617 | 0.1 | air | 11 in the patent |
| 13 | 6.402 | 1.593 | 1.525 / 56.282 | 12 in the patent, element 7, asphere |
| 14 | -44.653 | 0.16 | air | 13 in the patent, asphere |
| 15 | infinity | 0.4 | 1.517 / 64.167 | 14 in the patent |
| 16 | infinity | 2.6 | air | 15 in the patent |
| 17 | infinity | 0.4 | 1.517 / 64.167 | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.4698E-03 | -1.7776E-04 | 4.3759E-06 | -6.0374E-08 | 4.1562E-10 |
| 2 | 0 | -2.1379E-02 | 2.7285E-03 | -1.2935E-04 | 5.4697E-07 | 1.357E-10 |
| 3 | 2.37061789 | 2.2603E-02 | -3.5598E-03 | 3.0887E-04 | -8.3077E-06 | 9.9753E-09 |
| 4 | 21.10491474 | 1.0533E-01 | -2.0386E-02 | -1.6181E-04 | 3.1738E-04 | -4.1357E-08 |
| 5 | 3.152173374 | 4.3596E-02 | -1.9481E-02 | 3.3988E-03 | -4.8219E-04 | 4.9754E-07 |
| 6 | 98.98992138 | 1.7986E-02 | -4.3751E-03 | 1.623E-03 | -5.2264E-04 | 2.7538E-07 |
| 13 | -0.101293929 | 1.4683E-03 | -1.0365E-03 | 1.4882E-04 | -6.2329E-06 | -4.5682E-09 |
| 14 | -98.98823176 | 6.0123E-03 | -1.9094E-03 | 1.9656E-04 | -6.4506E-06 | 7.6247E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 75 deg | 2.84 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
- The stop lies between the two lens groups (between L4 and L5); its position within that 0.685
  space is not printed and is put in the middle.
