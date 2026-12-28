# Zoom lens, 10 elements, 14.49 to 40.529 mm, f/3.64 to 5.82

- lens: US8659836B2/embodiment-1
- source: US8659836B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.529
- f_number: 3.64 to 5.82
- half_field_deg: 41.04 to 14.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 10 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.529 mm at f/3.64 to 5.82, with a half field of 41.04 to 14.88 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.64059 | 41.0405 | 17.603 | 1.7543 | 5.6723 | 14.198763 |
| 2 | 24.234 | 5.61615 | 24.5011 | 6.8798 | 6.2591 | 6.3139 | 14.1983 |
| 3 | 40.5295 | 5.82464 | 14.8768 | 0.6 | 13.2454 | 8.0834 | 14.197043 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5683 | 0.65 | 1.91082 / 35.2 | element 1 |
| 2 | 8.5231 | 5.2498 | air |  |
| 3 | -16.6766 | 0.4 | 1.5825 / 59.4 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 34.396 | 1.2993 | 1.94595 / 18 | element 3 |
| 6 | 260.7164 | d6 | air |  |
| 7 | 11.9461 | 2.2378 | 1.772 / 50 | element 4, asphere |
| 8 | -77.5774 | 1 | air | asphere |
| 9 | infinity | 2.1816 | air | stop |
| 10 | 80.104 | 0.6395 | 1.8061 / 33.3 | element 5 |
| 11 | 7.0344 | 2.7874 | 1.497 / 81.6 | element 6 |
| 12 | -22.5208 | 1.2 | air |  |
| 13 | 38.9175 | 1.2082 | 1.53172 / 48.8 | element 7 |
| 14 | -129.7685 | d14 | air |  |
| 15 | -2520.0317 | 0.5 | 1.854 / 40.4 | element 8, asphere |
| 16 | 13.3607 | d16 | air | asphere |
| 17 | -35.5134 | 1.1912 | 1.54 / 56 | element 9, asphere |
| 18 | -32.3159 | 0.2 | air | asphere |
| 19 | 27.4396 | 2.8953 | 1.7495 / 35 | element 10 |
| 20 | -1000 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.1433E-04 | -2.73642E-06 | -1.81751E-07 | 8.35162E-09 | -1.42478E-10 | 8.84996E-13 |
| 4 | 0 | 3.22844E-05 | -1.66729E-06 | -2.57482E-07 | 1.10947E-08 | -1.8805E-10 | 1.18679E-12 |
| 7 | 0 | -5.69498E-05 | 2.13494E-06 | -9.94478E-08 | 1.3831E-09 | 0 | 0 |
| 8 | 0 | 4.69992E-05 | 1.60144E-06 | -8.851E-08 | 1.33183E-09 | 0 | 0 |
| 15 | 0 | 1E-04 | -2.38593E-08 | -2.79111E-07 | 8.03822E-09 | 0 | 0 |
| 16 | 0 | 1.17667E-04 | 1.24041E-06 | -3.69879E-07 | 9.11802E-09 | 0 | 0 |
| 17 | 0 | 2.70193E-05 | 3.42308E-06 | -3.03103E-08 | 1.38982E-10 | -1.18135E-11 | 1.29681E-13 |
| 18 | 0 | -4.85731E-06 | 3.42655E-06 | -7.08312E-08 | 1.51182E-09 | -2.61077E-11 | 1.65571E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0405 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.5295 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
