# Wide-angle lens, 10 elements, 2 mm, f/2

- lens: US10197779B2/embodiment-3
- source: US10197779B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 10 elements and 6 aspheric surfaces. The focal length is 2 mm
at f/2, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.195 | 1.2 | 1.804 / 46.6 | element 1 |
| 2 | 11.653 | 5 | air |  |
| 3 | 14.557 | 0.7 | 2.001 / 29.1 | element 2 |
| 4 | 6.859 | 4.19 | air |  |
| 5 | 20.501 | 0.5 | 1.8061 / 40.7 | element 3, asphere |
| 6 | 5.716 | 3.99 | air | asphere |
| 7 | -73.177 | 0.45 | 1.59522 / 67.7 | element 4 |
| 8 | 9.142 | 0.86 | air |  |
| 9 | 13.936 | 0.45 | 2.10205 / 16.8 | element 5 |
| 10 | 7.462 | 10.57 | 2.00069 / 25.5 | element 6 |
| 11 | -13.962 | 4.64 | air |  |
| 12 | infinity | 2.56 | air | stop |
| 13 | 6.32 | 1.94 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -17.197 | 0.09 | air | asphere |
| 15 | 66.768 | 1.39 | 1.497 / 81.5 | element 8 |
| 16 | -5.178 | 0.45 | 1.84666 / 23.8 | element 9 |
| 17 | 16.143 | 2.64 | air |  |
| 18 | 13.935 | 3.54 | 1.55332 / 71.7 | element 10, asphere |
| 19 | -5.438 | 1.2 | air | asphere |
| 20 | infinity | 1.5 | 1.5163 / 64.1 |  |
| 21 | infinity | 2.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 2.00114 | -1.01987E-04 | -5.728E-06 | -7.9018E-08 | 2.6292E-09 |
| 6 | -0.0726641 | -3.63561E-04 | -2.44288E-05 | -2.31468E-07 | -2.01264E-09 |
| 13 | -3.5184 | 2.29819E-03 | 3.0757E-04 | -3.86576E-05 | 3.46968E-06 |
| 14 | 4.84763 | 1.34834E-03 | 2.43191E-04 | 0 | 0 |
| 18 | -3.04798 | -6.21861E-04 | 2.90573E-05 | 1.09122E-06 | -4.37169E-08 |
| 19 | -3.38885 | -1.03947E-03 | 4.88982E-05 | 2.37243E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.43 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 4.76 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
