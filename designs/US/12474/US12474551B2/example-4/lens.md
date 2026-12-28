# Camera lens, 9 elements, 30.846 mm, f/3.6

- lens: US12474551B2/example-4
- source: US12474551B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.846
- f_number: 3.6
- half_field_deg: 23.79
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 6 aspheric surfaces. The focal length is 30.846 mm at f/3.6, with a half field of 23.79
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
- Half field: 23.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.48558 | 1.22 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 10.15267 | 1.429 | air | asphere |
| 3 | 184.53951 | 0.81 | 1.95375 / 32.32 | element 2 |
| 4 | 29.40389 | 2.246 | air |  |
| 5 | 25.86823 | 4.614 | 1.95906 / 17.47 | element 3 |
| 6 | 225.71336 | 2.055 | air |  |
| 7 | infinity | 1.621 | air | stop |
| 8 | 33.80869 | 7.5 | 1.497 / 81.54 | element 4 |
| 9 | -14.14553 | 0.672 | air |  |
| 10 | -14.49127 | 1 | 1.80809 / 22.76 | element 5 |
| 11 | 35.16723 | 3.46 | 1.497 / 81.54 | element 6 |
| 12 | -27.3005 | 0.849 | air |  |
| 13 | 42.33634 | 4.838 | 1.8061 / 40.73 | element 7, asphere |
| 14 | -17.05218 | 1.5 | air | asphere |
| 15 | 90.99998 | 1.619 | 1.95906 / 17.47 | element 8 |
| 16 | -79.92672 | 0.512 | air |  |
| 17 | -73.8699 | 0.85 | 1.8061 / 40.73 | element 9, asphere |
| 18 | 14.95017 | 32.23 | air | asphere |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.0854202E-04 | 0 | -1.0352729E-05 | 0 | 1.0392103E-07 | 0 | 7.74513E-10 |
| 2 | 0 | 7.2796878E-04 | 0 | -5.0623487E-06 | 0 | -1.174389E-07 | 0 | 4.4114491E-09 |
| 13 | 0 | -2.6000323E-05 | 0 | 2.0272118E-07 | 0 | -2.672253E-09 | 0 | 3.0845712E-12 |
| 14 | 0 | 4.168044E-05 | 0 | -3.3537298E-08 | 0 | 3.1500249E-09 | 0 | -8.1633195E-11 |
| 17 | 0 | 1.0997974E-05 | -1.5978941E-07 | -9.0914574E-08 | -6.6929895E-09 | 4.9982165E-10 | -6.6743409E-10 | 1.985036E-10 |
| 18 | 0 | 8.6642618E-06 | 9.593566E-07 | -5.793608E-08 | -8.2467127E-09 | -4.6271758E-10 | -9.0298485E-11 | -6.4503441E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.4189941E-11 | 0 | -8.683491E-13 | 0 | 2.0065945E-14 | 0 |
| 2 | 0 | -9.7654559E-11 | 0 | 1.087536E-11 | 0 | -2.3698148E-13 | 0 |
| 13 | 0 | -6.3261887E-13 | 0 | 2.0777713E-14 | 0 | -1.4830036E-16 | 0 |
| 14 | 0 | 5.3989425E-13 | 0 | 1.7921256E-15 | 0 | -3.4267169E-18 | 0 |
| 17 | -2.7320203E-11 | 1.409813E-13 | 1.0574036E-13 | 3.2846175E-14 | -4.1184101E-15 | -4.9817834E-16 | -7.3092979E-17 |
| 18 | -5.2438361E-12 | -6.7176783E-13 | -7.0657278E-14 | 2.5785519E-15 | 8.7972245E-16 | 7.8269854E-16 | 3.7539496E-16 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 |
| 17 | 5.7873443E-17 | -2.8923142E-18 | -3.1104734E-19 |
| 18 | 4.0005258E-17 | -1.067555E-17 | -4.5991435E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.846 | mm | 0.123 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.79 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
