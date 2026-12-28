# Zoom lens, 6 elements, 4.218 to 19.866 mm, f/2.92 to 6.16

- lens: US8004772B2/table-29
- source: US8004772B2
- example: Table 29, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.218 to 19.866
- f_number: 2.92 to 6.16
- half_field_deg: 45.54 to 10.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.218 to 19.866 mm at f/2.92 to 6.16,
with a half field of 45.54 to 10.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2182 | 2.9181 | 45.5442 | 14.1856 | 2.161 | 3.7591 | 0.898428 |
| 2 | 10.9848 | 4.94788 | 19.1934 | 3.9014 | 11.4996 | 1.6955 | 0.857649 |
| 3 | 19.8661 | 6.15928 | 10.7826 | 0.2 | 19.9321 | 1.6476 | 0.898928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.05 | 1.06 | 1.8528 / 39 | element 1, asphere |
| 2 | 5.462 | 1.504 | air | asphere |
| 3 | 8.606 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 4.367 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -67.535 | 0 | air |  |
| 7 | -67.535 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.801 | 0.477 | air |  |
| 9 | 12.232 | 1.144 | 1.7725 / 49.6 | element 5 |
| 10 | -16.773 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 145.661 | 1.334 | 1.60602 / 57.4 | element 6, asphere |
| 13 | -11.92 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.04043E-06 | 8.38044E-08 | 3.68394E-10 | 1.11988E-11 | 0 | 0 |
| 2 | -1.14246 | 9.52084E-04 | 1.16305E-05 | -3.37781E-06 | 2.84249E-07 | -9.68993E-09 | 1.17859E-10 |
| 3 | 0 | 2.77587E-04 | 7.49692E-06 | -2.20563E-06 | 1.70898E-07 | -5.50993E-09 | 6.41238E-11 |
| 5 | -0.243504 | -3.613E-04 | 1.01452E-05 | -3.95475E-06 | 2.05823E-07 | 0 | 0 |
| 12 | 0 | -3.11808E-04 | 1.60552E-05 | -9.71795E-07 | 2.22891E-07 | -2.85194E-09 | 0 |
| 13 | 0 | 3.67285E-05 | -1.4833E-05 | 2.12933E-06 | 5.52463E-08 | 2.05349E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2182 | mm | 0.0169 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89844 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5442 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 10.9848 | mm | 0.0439 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8577 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 19.8661 | mm | 0.0795 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89904 | mm | 0.00993 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (calculated 3.61222): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
