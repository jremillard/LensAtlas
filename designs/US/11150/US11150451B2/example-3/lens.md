# Zoom lens, 14 elements, 51.49 to 242.46 mm, f/4.49 to 6.35

- lens: US11150451B2/example-3
- source: US11150451B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.49 to 242.46
- f_number: 4.49 to 6.35
- half_field_deg: 16 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 14 elements and one aspheric surface. The focal
length is 51.49 to 242.46 mm at f/4.49 to 6.35, with a half field of 16 to 3.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 51.49 | 4.49 | 16 | 2.623 | 29.11 | 21.608 | 19.71979 |
| 2 | 146.98 | 5.35 | 5.5 | 30.816 | 11.057 | 10.801 | 43.124744 |
| 3 | 242.46 | 6.35 | 3.4 | 37.312 | 1.75 | 2.284 | 70.636989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.50796 | 3.877 | 1.5168 / 63.9 | element 1 |
| 2 | 160.826 | 0.15 | air |  |
| 3 | 60.9327 | 2 | 1.8919 / 37.1 | element 2 |
| 4 | 35.47039 | 7.429 | 1.49782 / 82.6 | element 3 |
| 5 | -263.78226 | d5 | air |  |
| 6 | 143.24691 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 45.94533 | 2.613 | air |  |
| 8 | -93.19985 | 1.5 | 1.755 / 52.3 | element 5 |
| 9 | 98.93609 | 2.6 | air |  |
| 10 | -59.00326 | 1.5 | 1.755 / 52.3 | element 6 |
| 11 | 49.53829 | 3.099 | 1.80809 / 22.7 | element 7 |
| 12 | -395.65819 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 26.4 | 4.435 | 1.61557 / 64.2 | element 8, asphere |
| 15 | -108.15758 | 1.5 | 1.65055 / 33 | element 9 |
| 16 | 1060.5067 | 14.393 | air |  |
| 17 | 131.84354 | 1.5 | 2.001 / 29.1 | element 10 |
| 18 | 23.34947 | 3.867 | 1.49782 / 82.6 | element 11 |
| 19 | -62.51733 | 0.405 | air |  |
| 20 | 73.9824 | 2.633 | 1.7632 / 29.5 | element 12 |
| 21 | -140.65166 | d21 | air |  |
| 22 | -69.02433 | 2.77 | 1.85895 / 22.7 | element 13 |
| 23 | -32.89941 | 4.169 | air |  |
| 24 | -26.76944 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | 105.64282 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.74297E-06 | -3.79343E-09 | 1.13866E-11 | -1.06621E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.49 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.721 | mm | 0.0789 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.0 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 146.98 | mm | 0.588 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.125 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.5 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 242.46 | mm | 0.97 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.648 | mm | 0.283 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
