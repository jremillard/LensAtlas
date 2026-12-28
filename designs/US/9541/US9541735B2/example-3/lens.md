# Wide-angle lens, 4 elements, 0.626 mm, f/2.86

- lens: US9541735B2/example-3
- source: US9541735B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.626
- f_number: 2.86
- half_field_deg: 89.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 7
aspheric surfaces. The focal length is 0.626 mm at f/2.86, with a half field of 89.6 degrees.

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
- Half field: 89.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.424 | 1.472 | 1.5438 / 55.57 | element 1 |
| 2 | 5.702 | 2.324 | air | asphere |
| 3 | 9.991 | 0.852 | 1.5438 / 55.57 | element 2, asphere |
| 4 | 1.015 | 2.588 | air | asphere |
| 5 | 2.193 | 1.478 | 1.6142 / 25.58 | element 3, asphere |
| 6 | 6.423 | 0.478 | air | asphere |
| 7 | infinity | 0.061 | air | stop |
| 8 | 23.806 | 0.903 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -0.84 | 1.584 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.4276 | -1.679E-03 | -8.67E-07 | -6.639E-07 | 7.987E-08 | -3.45E-09 | 0 |
| 3 | 2.937 | 3.45E-03 | -4.193E-04 | 1.455E-05 | -1.47E-07 | -2.54E-09 | 0 |
| 4 | -1.068 | 7.515E-02 | -4.103E-03 | 8.355E-03 | 3.959E-04 | -1.212E-04 | 0 |
| 5 | 1.458 | 1.636E-02 | 4.456E-03 | 2.394E-03 | 2.706E-03 | -5.899E-04 | 0 |
| 6 | 56.39 | 1.363E-01 | 1.682E-01 | 4.825E-01 | -1.939E+00 | 2.452E+00 | -4.488E-01 |
| 8 | 0 | -2.086E-01 | -8.477E-01 | -4.918E+00 | -1.82E+00 | 2.464E+02 | 1.414E+03 |
| 9 | -0.826 | -3.34E-02 | -6.119E-02 | -1.11E-01 | -1.362E-01 | -5.222E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.626 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 1.313 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
