# Zoom lens, 19 elements, 4.636 to 106.076 mm, f/2.91 to 5.41

- lens: US8339501B2/embodiment-5
- source: US8339501B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.636 to 106.076
- f_number: 2.91 to 5.41
- half_field_deg: 41.9 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 19 elements and 4 aspheric surfaces. The focal length is 4.636 to 106.076 mm at f/2.91 to
5.41, with a half field of 41.9 to 2.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d25 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6361 | 2.91195 | 41.9027 | 0.5323 | 33.7145 | 8.1474 | 7.2301 | 0.400006 |
| 2 | 22.0631 | 3.88567 | 10.0339 | 24.4244 | 8.9172 | 12.798 | 15.3645 | 0.405467 |
| 3 | 106.0758 | 5.40696 | 2.1038 | 40.8105 | 2.0424 | 33.8268 | 7.7453 | 0.378759 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.417 | 1.25 | 1.90366 / 31.3 | element 1 |
| 2 | 58.768 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 58.768 | 4.097 | 1.48749 / 70.4 | element 3 |
| 4 | -373.326 | 0.15 | air |  |
| 5 | 59.443 | 3.206 | 1.497 / 81.6 | element 4 |
| 6 | 546.964 | 0.15 | air |  |
| 7 | 35.102 | 3.444 | 1.497 / 81.6 | element 5 |
| 8 | 95.819 | d8 | air |  |
| 9 | 5000 | 1.2 | 1.8047 / 41 | element 6, asphere |
| 10 | 7.359 | 4.637 | air | asphere |
| 11 | -21.162 | 0.7 | 1.7725 / 49.6 | element 7 |
| 12 | 25.737 | 0.01 | 1.56732 / 42.8 | element 8 |
| 13 | 25.737 | 1.225 | 1.94595 / 18 | element 9 |
| 14 | 74.252 | 0.16 | air |  |
| 15 | 20.625 | 1.484 | 1.92286 / 20.9 | element 10 |
| 16 | 84.476 | d16 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 14.608 | 1.772 | 1.58332 / 59.1 | element 11, asphere |
| 19 | -54.741 | 4.254 | air |  |
| 20 | 20.624 | 1.536 | 1.60311 / 60.7 | element 12 |
| 21 | -27.845 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | -27.845 | 0.7 | 1.8061 / 33.3 | element 14 |
| 23 | 14.196 | 0.552 | air |  |
| 24 | 131.706 | 1.375 | 1.497 / 81.6 | element 15 |
| 25 | -17.083 | d25 | air |  |
| 26 | 20.388 | 2.163 | 1.60311 / 60.7 | element 16 |
| 27 | -25.57 | 0.01 | 1.56732 / 42.8 | element 17 |
| 28 | -25.57 | 0.6 | 1.71736 / 29.5 | element 18 |
| 29 | -140.691 | d29 | air |  |
| 30 | 241.969 | 1.28 | 1.5168 / 64.2 | element 19, asphere |
| 31 | 69.18 | 0.5 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 1.92281E-04 | -4.38768E-06 | 6.19331E-08 | -5.38323E-10 | 1.99361E-12 | 0 | 0 |
| 10 | 0.0581002 | 1.31353E-04 | -3.76307E-07 | -2.12284E-07 | 8.32103E-09 | -1.51984E-10 | 0 | 0 |
| 18 | 0 | -7.13421E-05 | 2.82399E-08 | 6.52635E-09 | -6.6117E-11 | 4.26966E-12 | -2.39792E-13 | -4.42031E-14 |
| 30 | 0 | 2.32128E-05 | 1.75846E-06 | 8.39016E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6361 | mm | 0.0185 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40002 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.9027 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 22.0631 | mm | 0.0883 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40555 | mm | 0.011 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.0339 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 106.0758 | mm | 0.424 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37983 | mm | 0.053 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.1038 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
