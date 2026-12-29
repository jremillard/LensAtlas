# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-3
- source: US9557537B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2259 | 0.6103 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.5729 | 0.1432 | air | asphere |
| 3 | 5.682 | 0.2615 | 1.63854 / 55.38 | element 2 |
| 4 | 2.4975 | 2.0323 | air |  |
| 5 | -7.9538 | 0.3109 | 1.7725 / 49.6 | element 3 |
| 6 | 5.4817 | 1.6973 | air |  |
| 7 | 54.63 | 0.3487 | 1.62299 / 58.16 | element 4 |
| 8 | 8.6925 | 0.7728 | air |  |
| 9 | -27.9624 | 0.5528 | 1.51633 / 64.14 | element 5 |
| 10 | -7.1216 | 1.2025 | air |  |
| 11 | 16.8686 | 0.6588 | 1.62588 / 35.7 | element 6 |
| 12 | -10.8668 | 0.1348 | air |  |
| 13 | 13.1168 | 0.4746 | 1.48749 / 70.23 | element 7 |
| 14 | -38.7199 | 0.2412 | air |  |
| 15 | -40.9562 | 0.2179 | 1.618 / 63.33 | element 8 |
| 16 | 3.5805 | 0.4061 | air |  |
| 17 | 3.8837 | 0.9331 | 1.51742 / 52.43 | element 9 |
| 18 | -15.7545 | 4.4263 | air |  |
| 19 | 9.6326 | 0.2178 | 1.801 / 34.97 | element 10 |
| 20 | 3.9908 | 0.6198 | 1.48749 / 70.23 | element 11 |
| 21 | -5.5024 | 0.1477 | air |  |
| 22 | -61.7265 | 0.2179 | 1.51633 / 64.14 | element 12 |
| 23 | -7.8192 | 0.3004 | air |  |
| 24 | -2.7176 | 0.2179 | 1.7725 / 49.6 | element 13 |
| 25 | 2.242 | 0.0261 | air |  |
| 26 | 2.3859 | 0.4259 | 1.48749 / 70.23 | element 14 |
| 27 | -5.2299 | 0.0261 | air |  |
| 28 | 2.8413 | 0.9282 | 1.51633 / 64.14 | element 15 |
| 29 | -3.1161 | 0.0262 | air |  |
| 30 | 11.408 | 0.2179 | 1.804 / 46.57 | element 16 |
| 31 | 1.7454 | 0.0262 | air |  |
| 32 | 1.8397 | 0.3658 | 1.618 / 63.33 | element 17 |
| 33 | -8.7181 | 3.8806 | air |  |
| 34 | infinity | 0.2615 | 1.50847 / 61.19 |  |
| 35 | infinity | -0.00793 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.78066E-02 | 1.98176E-02 | -8.20734E-03 | 6.43743E-04 | 1.86718E-04 | -1.75525E-05 | -4.41106E-06 |
| 2 | -3.79783 | 3.23688E-02 | 1.07966E-02 | -3.19796E-03 | -5.45205E-04 | 3.72351E-05 | 2.40233E-05 | 3.10653E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 2.0713E-07 | 4.58316E-08 | 3.70603E-09 |
| 2 | -1.10505E-06 | 1.25174E-07 | -1.74649E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.054 | mm | 0.0162 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
