# Zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1

- lens: US8279531B2/table-2
- source: US8279531B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 22.062
- f_number: 3.42 to 6.1
- half_field_deg: 41.07 to 9.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to 22.062 mm at f/3.42 to 6.1,
with a half field of 41.07 to 9.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.42032 | 41.0733 | 16.8199 | 3.8 | 2.8093 | 0.36928 |
| 2 | 10.9698 | 5.37244 | 19.4013 | 8.0052 | 5.5758 | 9.8482 | 0.372278 |
| 3 | 22.0617 | 6.0997 | 9.6628 | 0.9 | 13.1619 | 9.3673 | 0.398591 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.9877 | 0.7 | 1.8047 / 41 | element 1 |
| 2 | 10.4292 | 2.15 | air | asphere |
| 3 | infinity | 8.7 | 1.84666 / 23.8 |  |
| 4 | infinity | 2.2588 | air |  |
| 5 | -6.7395 | 0.4 | 1.72916 / 54.7 | element 2 |
| 6 | -156.1185 | 1.3569 | 1.84666 / 23.8 | element 3 |
| 7 | -13.2992 | d7 | air |  |
| 8 | infinity | -0.2 | air | stop |
| 9 | 6.9601 | 2.3736 | 1.51443 / 63.3 | element 4, asphere |
| 10 | -58.4067 | 0.4796 | air |  |
| 11 | 10.6045 | 2.4111 | 1.497 / 81.6 | element 5 |
| 12 | -13.185 | 0.4 | 1.8061 / 33.3 | element 6 |
| 13 | 11.0146 | 0.5234 | air |  |
| 14 | 14.6387 | 1.7254 | 1.51443 / 63.3 | element 7, asphere |
| 15 | -13.7059 | d15 | air |  |
| 16 | -21.978 | 0.7 | 1.60602 / 57.4 | element 8, asphere |
| 17 | 7.8367 | d17 | air |  |
| 18 | 14.9253 | 3.192 | 1.60602 / 57.4 | element 9, asphere |
| 19 | -15.1979 | 3 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.49464E-04 | -1.58314E-06 | 4.17563E-09 | -4.79826E-10 |
| 9 | -0.582917 | 1.30605E-04 | 1.98173E-08 | 9.67527E-08 | 9.66103E-10 |
| 14 | 0 | -1.03877E-03 | -5.4019E-06 | -9.66942E-07 | 0 |
| 16 | 0 | 8.21295E-05 | -1.4907E-05 | 1.34122E-06 | 0 |
| 18 | 0 | 8.39781E-05 | -2.02414E-06 | -2.87245E-07 | 0 |
| 19 | 0 | 4.71514E-04 | -1.90431E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.36937 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0733 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.9698 | mm | 0.0439 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37248 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 22.0617 | mm | 0.0882 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39889 | mm | 0.011 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
