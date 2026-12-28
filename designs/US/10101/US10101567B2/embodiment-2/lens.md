# Wide-angle lens, 5 elements, 2.933 mm, f/1.8

- lens: US10101567B2/embodiment-2
- source: US10101567B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.933
- f_number: 1.8
- half_field_deg: 101
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system for electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.933 mm at f/1.8, with a half field of 101 degrees.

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
- Half field: 101 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.40521022 | 1.807 | 1.565 / 58 | element 1, asphere |
| 2 | 11.42800482 | 6.698 | air | asphere |
| 3 | -1846.059424 | 6.401 | 1.565 / 58 | element 2, asphere |
| 4 | 7.80742188 | 14.555 | air | asphere |
| 5 | infinity | -0.093 | air | stop |
| 6 | 12.26376952 | 8.455 | 1.565 / 58 | element 3, asphere |
| 7 | -9.36381786 | 0.05 | air | asphere |
| 8 | 8.853624299 | 3.707 | 1.565 / 58 | element 4, asphere |
| 9 | -5.446030318 | 0.05 | air | asphere |
| 10 | -5.376228349 | 3.206 | 1.661 / 20.4 | element 5, asphere |
| 11 | 17.28060778 | 0.6 | air | asphere |
| 12 | infinity | 0.5 | 1.517 / 64.135 |  |
| 13 | infinity | 3.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.2760818 | -3.985045E-07 | -1.454211E-09 | 8.054987E-13 | 2.812251E-14 |
| 2 | -0.2953288 | -1.236862E-04 | -6.541136E-09 | -3.884602E-10 | -1.156286E-16 |
| 3 | -50 | -5.515974E-06 | -5.917431E-08 | -4.328105E-10 | -8.733975E-13 |
| 4 | 0.001166687 | 4.447619E-04 | 3.680621E-06 | -9.310675E-08 | -1.069383E-14 |
| 6 | -0.2405905 | -3.432528E-04 | -5.956909E-06 | -2.839445E-07 | 2.503566E-10 |
| 7 | 0.4692044 | -1.748196E-04 | 9.404724E-07 | 3.072535E-07 | -1.012027E-08 |
| 8 | -1.03679 | -1.519665E-04 | -3.077811E-06 | -2.95309E-07 | -2.703738E-08 |
| 9 | -0.810052 | 4.595245E-04 | 3.522857E-05 | 5.059092E-08 | -2.633892E-08 |
| 10 | -0.8772954 | 6.300031E-04 | 2.757624E-05 | 1.091063E-06 | -2.292062E-08 |
| 11 | 12.03953 | 7.811457E-04 | -4.594072E-05 | 6.852191E-07 | 1.151372E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9335 | mm | 0.0117 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.647 | mm | 0.197 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.7 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.911 | mm | 0.0873 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.565 | mm | 0.0525 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.82 | mm | 0.0466 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -5.87278): printed focal lengths are computed at the
  555 nm reference wavelength; the V=20.4 index is a d-line value.
