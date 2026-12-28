# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8780451B2/embodiment-4
- source: US8780451B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.04 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.04 to 14.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64019 | 40.039 | 19.8761 | 2.0672 | 6.0236 | 14.198554 |
| 2 | 24.234 | 5.61748 | 24.2623 | 7.8944 | 6.2175 | 7.449 | 14.198077 |
| 3 | 40.5302 | 5.82496 | 14.6961 | 0.6 | 12.935 | 9.2094 | 14.197076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7897 | 0.75 | 1.91082 / 35.2 | element 1 |
| 2 | 9.6647 | 5.3818 | air |  |
| 3 | -20.8513 | 0.45 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 31.058 | 1.3955 | 1.94595 / 18 | element 3 |
| 6 | 110.6473 | d6 | air |  |
| 7 | 12.2387 | 2.0855 | 1.772 / 50 | element 4, asphere |
| 8 | -173.8533 | 1 | air | asphere |
| 9 | infinity | 2.1744 | air | stop |
| 10 | 42.5615 | 0.9131 | 1.8061 / 33.3 | element 5 |
| 11 | 7.0499 | 2.6361 | 1.497 / 81.6 | element 6 |
| 12 | -27.37 | 1.5 | air |  |
| 13 | 43.1942 | 1.2558 | 1.53172 / 48.8 | element 7 |
| 14 | -206.1252 | d14 | air |  |
| 15 | -175.9743 | 0.3 | 1.81 / 41 | element 8, asphere |
| 16 | 13.2386 | d16 | air | asphere |
| 17 | 46.6687 | 3.3607 | 1.81 / 41 | element 9, asphere |
| 18 | -48.0451 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.69222E-05 | -3.15767E-06 | 3.88535E-08 | -2.93421E-10 |
| 4 | 0 | 3.22844E-05 | -3.16521E-06 | 3.6583E-08 | -2.45708E-10 |
| 7 | 0 | -3.89924E-05 | 1.235E-06 | -5.24843E-08 | 7.15332E-10 |
| 8 | 0 | 4.14186E-05 | 1.03201E-06 | -5.09447E-08 | 7.48549E-10 |
| 15 | 0 | 1E-04 | -6.51647E-06 | 1.03955E-07 | 3.85551E-10 |
| 16 | 0 | 1.23214E-04 | -6.41298E-06 | 7.58562E-08 | 3.50682E-10 |
| 17 | 0 | -2.33445E-05 | 4.80516E-07 | -1.02686E-09 | -3.03671E-11 |
| 18 | 0 | -3.49005E-05 | 1.41732E-07 | 4.37798E-09 | -5.44451E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.039 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.2623 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 40.5302 | mm | 0.162 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.6961 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
