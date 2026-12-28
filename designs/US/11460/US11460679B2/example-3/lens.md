# Wide-angle lens, 5 elements, 1.09 mm, f/2

- lens: US11460679B2/example-3
- source: US11460679B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.09
- f_number: 2
- half_field_deg: 103
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 6 aspheric surfaces. The focal length is 1.09 mm at f/2, with a half field of 103
degrees.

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
- Half field: 103.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.8693 | 1.5784 | 1.773 / 49.61 | element 1 |
| 2 | 2.3321 | 2.4507 | air |  |
| 3 | 28 | 0.7 | 1.535 / 56.11 | element 2, asphere |
| 4 | 1.4945 | 0.7363 | air | asphere |
| 5 | 15 | 1.1771 | 1.921 / 23.95 | element 3 |
| 6 | -5.0429 | 1.0395 | air |  |
| 7 | infinity | 0.5554 | air | stop |
| 8 | 2.4566 | 1.4223 | 1.535 / 56.11 | element 4, asphere |
| 9 | -0.9795 | 0.05 | air | asphere |
| 10 | -0.8697 | 0.4 | 1.661 / 20.37 | element 5, asphere |
| 11 | -1.6934 | 0.2 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 1.9801 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.911302E-02 | 1.041511E-02 | -1.415962E-03 | -3.014215E-04 | 1.354567E-04 | -1.321812E-05 | 0 |
| 4 | 0 | -7.765487E-02 | 4.429496E-02 | -1.132025E-01 | 1.526696E-01 | -1.186988E-01 | 4.690625E-02 | -7.587189E-03 |
| 8 | 0 | 2.24582E-03 | -1.320357E-02 | -6.849677E-04 | -1.080274E-02 | 3.832315E-03 | 0 | 0 |
| 9 | -0.6 | 1.951324E-01 | -7.969125E-02 | 6.33184E-02 | -2.788741E-02 | 5.472374E-03 | 1.159475E-04 | 0 |
| 10 | -0.9240279 | 1.980397E-01 | -1.003997E-01 | 1.395869E-01 | -9.640108E-02 | 3.454258E-02 | -5.345426E-03 | 0 |
| 11 | -0.5971269 | 8.490239E-02 | -1.517091E-02 | 4.481158E-02 | -2.579547E-02 | 9.553831E-03 | -1.952377E-03 | -6.293644E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.09 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
