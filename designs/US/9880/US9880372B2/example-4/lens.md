# Miniature camera lens, 5 elements, 3.08 mm, f/2.46

- lens: US9880372B2/example-4
- source: US9880372B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.46
- half_field_deg: 44.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.08 mm at f/2.46, with a half field of 44.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.012 | air | stop |
| 2 | 2.518 | 0.543 | 1.535 / 56.16 | element 1, asphere |
| 3 | -2.928 | 0.242 | air | asphere |
| 4 | -1.868 | 0.22 | 1.614 / 25.58 | element 2, asphere |
| 5 | -14.988 | 0.094 | air | asphere |
| 6 | 13.008 | 0.321 | 1.544 / 55.57 | element 3, asphere |
| 7 | -11.467 | 0.181 | air | asphere |
| 8 | -2.686 | 0.425 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.996 | 0.344 | air | asphere |
| 10 | 3.579 | 0.545 | 1.544 / 55.57 | element 5, asphere |
| 11 | 0.944 | 0.34 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.174E-01 | -1.451E-01 | 2.008E-02 | -6.69E-01 | 2.332E-01 | 0 | 0 |
| 3 | 0 | -2.682E-01 | -7.935E-02 | 1.12E-01 | -1.873E-01 | 2.624E-01 | -3.913E-01 | 0 |
| 4 | 0 | -2.764E-01 | 4.359E-01 | 1.014E-01 | -7.993E-02 | -2.473E-01 | 1.552E-01 | 0 |
| 5 | 0 | -1.43E-01 | 2.807E-01 | 2.606E-02 | -2.738E-01 | 1.553E-01 | -3.702E-02 | 0 |
| 6 | 0 | -1.208E-01 | -2.874E-02 | 2.327E-01 | -1.798E-01 | 5.165E-02 | -1.377E-02 | 0 |
| 7 | 0 | -1.3E-01 | 4.789E-02 | 1.578E-02 | 4.886E-03 | -1.001E-03 | 3.494E-03 | 0 |
| 8 | 0 | 2.855E-02 | 1.061E-02 | 3.917E-04 | 3.654E-03 | 1.26E-03 | -2.751E-03 | 0 |
| 9 | -0.8359 | 2.259E-01 | -1.32E-01 | 1.212E-01 | -5.318E-02 | 1.426E-02 | 4.007E-03 | -3.018E-03 |
| 10 | 0 | -1.681E-01 | 4.44E-02 | -2.493E-02 | 1.254E-02 | -3.007E-03 | 4.904E-04 | -5.294E-05 |
| 11 | -4.449 | -8.413E-02 | 3.294E-02 | -1.204E-02 | 3.033E-03 | -5.141E-04 | 5.107E-05 | -2.176E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.13 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.6 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
