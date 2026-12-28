# Miniature camera lens, 5 elements, 2.92 mm, f/2.46

- lens: US9182572B2/embodiment-5
- source: US9182572B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.46
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.92 mm at f/2.46, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.117 | air | stop |
| 2 | 1.312 | 0.377 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.002 | 0.274 | air | asphere |
| 4 | -1.369 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.95 | 0.03 | air | asphere |
| 6 | 1.555 | 0.313 | 1.544 / 55.9 | element 3, asphere |
| 7 | -39.275 | 0.482 | air | asphere |
| 8 | -0.572 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.863 | 0.03 | air | asphere |
| 10 | 0.946 | 0.675 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.089 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0432 | -1.3659E-04 | 3.8106E-01 | -2.7358E+00 | 7.1354E+00 | -9.9582E+00 | 2.0595E+00 | 0 |
| 3 | -41.269 | -4.2394E-02 | -1.5406E+00 | 8.3446E+00 | -3.5084E+01 | 6.7084E+01 | -4.7658E+01 | 0 |
| 4 | -2.1514 | -3.7282E-02 | -2.3845E+00 | 1.4436E+01 | -5.6584E+01 | 1.3304E+02 | -1.4507E+02 | 5.4246E+01 |
| 5 | 14.744 | -2.9775E-01 | -1.3779E+00 | 1.0925E+01 | -3.0989E+01 | 4.9504E+01 | -3.7222E+01 | 9.2128E+00 |
| 6 | -8.7293 | -7.1364E-02 | -5.1048E-01 | 2.5736E+00 | -6.4119E+00 | 8.8536E+00 | -6.8586E+00 | 2.2764E+00 |
| 7 | -12.518 | 3.466E-01 | -7.584E-01 | 3.8488E-01 | 9.6497E-01 | -2.0088E+00 | 1.4371E+00 | -3.5879E-01 |
| 8 | -4.568 | -2.7518E-01 | 4.9174E-01 | -3.9703E-01 | 3.7026E-01 | -2.5901E-01 | 8.6868E-02 | -1.0507E-02 |
| 9 | -4.1681 | -1.8257E-01 | 1.7481E-01 | 1.9717E-01 | -2.8542E-01 | 1.3627E-01 | -3.0278E-02 | 2.6594E-03 |
| 10 | -7.7433 | -1.171E-01 | 6.2623E-02 | -2.9871E-02 | 1.0796E-02 | -2.3093E-03 | 2.5794E-04 | -1.1652E-05 |
| 11 | -5.7354 | -6.3195E-02 | 1.5223E-02 | -2.5114E-03 | -2.6451E-04 | 1.7157E-04 | -2.3947E-05 | 1.1708E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.39 | mm | 0.0271 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.06 | mm | 0.0325 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.09 | mm | 0.0407 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
