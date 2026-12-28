# Wide-angle lens, 4 elements, 0.744 mm, f/2.89

- lens: US9541735B2/example-5
- source: US9541735B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.744
- f_number: 2.89
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 7
aspheric surfaces. The focal length is 0.744 mm at f/2.89, with a half field of 90 degrees.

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
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.134 | 2.5 | 1.5438 / 55.57 | element 1 |
| 2 | 4.902 | 2.811 | air | asphere |
| 3 | -15.401 | 0.996 | 1.5438 / 55.57 | element 2, asphere |
| 4 | 1.052 | 1.2 | air | asphere |
| 5 | 2.126 | 1.53 | 1.6142 / 25.58 | element 3, asphere |
| 6 | 6.536 | 0.514 | air | asphere |
| 7 | infinity | 0.046 | air | stop |
| 8 | 24.196 | 0.952 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -0.824 | 1.855 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.3987 | -2.061E-03 | -2.307E-05 | -1.11E-06 | 8.778E-08 | -5.933E-09 | 0 |
| 3 | 0 | 4.149E-03 | -4.07E-04 | 1.467E-05 | -1.549E-07 | -2.619E-09 | 3.365E-10 |
| 4 | -1.1 | 8.604E-07 | -6.471E-03 | 7.255E-03 | 4.529E-04 | -2.496E-05 | 1.957E-05 |
| 5 | 1.45 | 2.769E-07 | 4.121E-03 | 2.481E-03 | 2.742E-03 | -6.073E-04 | 3.038E-05 |
| 6 | 60.48 | 1.422E-01 | 1.738E-01 | 3.796E-01 | -1.921E+00 | 3.264E+00 | -9.407E-02 |
| 8 | 0 | -1.881E-01 | -4.987E-01 | -4.318E+00 | -1.606E+01 | 2.056E+02 | 4.198E+03 |
| 9 | -0.8426 | -2.977E-02 | -7.484E-02 | -3.769E-02 | 6.827E-04 | 2.233E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.744 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 1.238 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
