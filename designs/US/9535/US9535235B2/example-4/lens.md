# Miniature camera lens, 5 elements, 2.96 mm, f/2.2

- lens: US9535235B2/example-4
- source: US9535235B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 2.96 mm at f/2.2, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.224 | 0.426 | 1.544 / 55.57 | element 1, asphere |
| 3 | 10.988 | 0.051 | air | asphere |
| 4 | 13.353 | 0.185 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.906 | 0.325 | air | asphere |
| 6 | infinity | 0.303 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.301 | air | asphere |
| 8 | -3.565 | 0.399 | 1.544 / 55.57 | element 3, asphere |
| 9 | -0.835 | 0.025 | air | asphere |
| 10 | 1.805 | 0.204 | 1.614 / 25.58 | element 4, asphere |
| 11 | 1.056 | 0.284 | air | asphere |
| 12 | -1.9849 | 0.202 | 1.535 / 56.16 | element 5, asphere |
| 13 | 4.4561 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.095 | -1.143E-01 | 9.929E-02 | -9.905E-01 | 8.262E-01 | 1.047E+00 | -3.362E+00 |
| 3 | 0 | -5.234E-01 | 2.175E+00 | -7.616E+00 | 1.779E+01 | -2.477E+01 | 1.39E+01 |
| 4 | 0 | -6.455E-01 | 3.65E+00 | -1.144E+01 | 2.489E+01 | -3.299E+01 | 1.911E+01 |
| 5 | -3.824 | -1.834E-01 | 1.744E+00 | -3.747E+00 | 6.188E+00 | -7.255E+00 | 4.199E+00 |
| 6 | 0 | -4.098E-01 | 2.652E-01 | -2.188E-01 | 1.11E+00 | -8.53E-01 | 0 |
| 7 | 0 | -4.195E-01 | 1.574E-01 | -2.245E-01 | 4.03E-01 | 0 | 0 |
| 8 | 0 | 1.462E-01 | -3.26E-01 | 2.316E-02 | 2.108E-01 | -1.584E-01 | 0 |
| 9 | -6.401 | -6.621E-02 | 1.753E-01 | -2.22E-01 | 1.355E-01 | -4.372E-02 | 3.142E-03 |
| 10 | 0 | -4.092E-01 | 9.389E-02 | 1.368E-02 | -5.921E-03 | 1.77E-03 | -1.281E-03 |
| 11 | -13.67 | -2.448E-01 | 1.141E-01 | -3.849E-02 | 1.344E-02 | -3.254E-03 | 2.531E-04 |
| 12 | 0 | 8.945E-02 | -1.733E-02 | 1.641E-03 | 5.221E-04 | 0 | 0 |
| 13 | 0 | -6.368E-02 | 5.938E-03 | -1.097E-03 | 1.031E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.78 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.7 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
