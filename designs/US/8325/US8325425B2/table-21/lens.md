# Zoom lens, 8 elements, 7 to 46.108 mm, f/3.43 to 5.97

- lens: US8325425B2/table-21
- source: US8325425B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 46.108
- f_number: 3.43 to 5.97
- half_field_deg: 31.06 to 4.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 7 to 46.108 mm at f/3.43 to 5.97,
with a half field of 31.06 to 4.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.0002 | 3.42534 | 31.0628 | 0.6 | 16.6466 | 2.3747 | 6.2903 | 0.507677 |
| 2 | 17.9935 | 4.28755 | 12.2142 | 6.5818 | 2.8215 | 3.4807 | 9.7403 | 0.547387 |
| 3 | 46.1078 | 5.96646 | 4.647 | 17.3687 | 1 | 17.1718 | 1.5619 | 0.501603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.67895 | 0.8 | 2.0017 / 20.6 | element 1 |
| 2 | 16.21267 | 3.2 | 1.72916 / 54.7 | element 2 |
| 3 | 174.7444 | d3 | air |  |
| 4 | -53.85976 | 1.1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.71997 | 0.9263 | air | asphere |
| 6 | 7.76084 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 16.00169 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.2808 | 2.5 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 7.80657 | 0.4 | 2.0017 / 20.6 | element 6 |
| 11 | 3.57214 | 0.5 | air |  |
| 12 | 9.44005 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 214.2213 | d13 | air |  |
| 14 | 12.42141 | 1.8 | 1.62299 / 58.1 | element 8, asphere |
| 15 | -75.23346 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.56239E-05 | -6.94009E-07 | 1.8122E-08 | -8.02787E-11 |
| 5 | -1.98341 | 1.07747E-03 | -7.31374E-06 | 1.86112E-07 | 5.59108E-10 |
| 9 | -0.353088 | 4.87967E-05 | 2.95696E-05 | -7.13705E-06 | 7.21043E-07 |
| 14 | 0 | 6.02721E-05 | 2.35414E-06 | -1.45477E-07 | 3.81222E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.0002 | mm | 0.028 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50774 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.0628 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 17.9935 | mm | 0.072 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5474 | mm | 0.009 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.2142 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 46.1078 | mm | 0.184 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50181 | mm | 0.0231 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.647 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
