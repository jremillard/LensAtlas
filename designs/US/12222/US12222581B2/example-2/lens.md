# Miniature camera lens, 5 elements, 3.72 mm, f/2

- lens: US12222581B2/example-2
- source: US12222581B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.72 mm at f/2, with a half field of 39.2
degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.2708 | 0.5874 | 1.535 / 55.69 | element 1, asphere |
| 3 | 6.7237 | 0.0605 | air | asphere |
| 4 | 7.5138 | 0.1818 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.6622 | 0.3639 | air | asphere |
| 6 | -64.7971 | 0.2795 | 1.614 / 25.59 | element 3, asphere |
| 7 | -18.5604 | 0.4865 | air | asphere |
| 8 | -6.9908 | 0.4898 | 1.535 / 55.69 | element 4, asphere |
| 9 | -1.4223 | 0.2536 | air | asphere |
| 10 | -10.334 | 0.493 | 1.535 / 55.69 | element 5, asphere |
| 11 | 1.3953 | 0.2 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5848 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.681454 | 2.00259E-02 | 1.928205E-01 | -7.164505E-01 | 1.606966E+00 | -2.035991E+00 | 1.373484E+00 | -4.241757E-01 |
| 3 | 3.773666 | -3.683668E-02 | -1.145835E+00 | 6.455213E+00 | -1.686276E+01 | 2.393143E+01 | -1.793817E+01 | 5.541887E+00 |
| 4 | -14.84195 | -8.386084E-02 | -8.930117E-01 | 6.954985E+00 | -1.999418E+01 | 3.043325E+01 | -2.41796E+01 | 7.920066E+00 |
| 5 | 3.611762 | -2.020477E-02 | -3.026823E-01 | 3.971371E+00 | -1.339128E+01 | 2.430755E+01 | -2.287393E+01 | 9.12551E+00 |
| 6 | 0 | -1.89702E-01 | -1.22086E-01 | 6.793398E-01 | -2.116079E+00 | 3.597545E+00 | -3.070937E+00 | 1.281882E+00 |
| 7 | 13.45107 | -1.730784E-01 | 1.265224E-01 | -6.713836E-01 | 1.652057E+00 | -2.205513E+00 | 1.589519E+00 | -4.263115E-01 |
| 8 | -86.66258 | 3.520168E-02 | -2.376705E-01 | 1.440507E-01 | 2.312053E-01 | -5.847606E-01 | 5.271167E-01 | -2.344631E-01 |
| 9 | -5.292544 | -3.703843E-02 | -9.956345E-02 | 1.363385E-01 | -6.037314E-02 | 2.28887E-02 | -1.700146E-02 | 8.511704E-03 |
| 10 | 9.991145 | -2.907995E-01 | 9.289225E-02 | 1.064997E-01 | -9.937681E-02 | 3.743879E-02 | -7.643431E-03 | 8.595529E-04 |
| 11 | -7.901635 | -1.803371E-01 | 1.294682E-01 | -7.195563E-02 | 2.986948E-02 | -9.070804E-03 | 1.911996E-03 | -2.605055E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 5.151836E-02 | -4.474406E-03 |
| 9 | -1.969446E-03 | 1.701966E-04 |
| 10 | -4.721221E-05 | 8.25587E-07 |
| 11 | 2.036921E-05 | -6.862909E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 3.07 | mm | 0.0614 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
