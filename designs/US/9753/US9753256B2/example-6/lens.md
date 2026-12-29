# Camera lens, 6 elements, 9.78 mm

- lens: US9753256B2/example-6
- source: US9753256B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.78
- f_number: 1.6
- half_field_deg: 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 9.78 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6851 | 1.3 | 1.5891 / 61.1 | element 1 |
| 2 | 5.1383 | 1.73981 | air |  |
| 3 | 16.029 | 2.5 | 1.5176 / 63.5 | element 2, asphere |
| 4 | -16.8086 | 0.1 | air | asphere |
| 5 | 6.403 | 2.65 | 1.883 / 40.8 | element 3 |
| 6 | 19.0103 | 0.9879 | air |  |
| 7 | infinity | 0.30064 | air | stop |
| 8 | -61.1494 | 0.70002 | 1.9228 / 18.9 | element 4 |
| 9 | 5.4621 | 0.91828 | air |  |
| 10 | -12.1786 | 2.45658 | 1.883 / 40.8 | element 5 |
| 11 | -6.8772 | 0.1 | air |  |
| 12 | 8.2431 | 2.30002 | 1.618 / 63.3 | element 6 |
| 13 | -100 | 5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.30544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -1.2122297E-03 | 1.3696011E-03 | -7.1383552E-04 | 2.4890633E-04 | -4.0674983E-05 | -1.3564392E-05 | 7.7003547E-06 |
| 4 | -1 | -8.0487055E-04 | 8.1164445E-04 | -6.8390789E-04 | 1.6003414E-04 | -9.3041614E-06 | -5.0412821E-06 | 1.5575402E-06 |

| surface | A10 |
|---|---|
| 3 | -1.0465075E-06 |
| 4 | -2.468452E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.78 | mm | 0.0391 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
