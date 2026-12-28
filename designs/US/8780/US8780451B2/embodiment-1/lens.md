# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8780451B2/embodiment-1
- source: US8780451B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.6 to 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 11 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.6 to 14.71 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64054 | 40.5973 | 17.8853 | 1.9392 | 5.0745 | 14.198765 |
| 2 | 24.234 | 5.30513 | 24.2052 | 6.8869 | 8.0113 | 5.1018 | 14.198499 |
| 3 | 40.5304 | 5.82425 | 14.7083 | 0.6 | 17.2462 | 7.0529 | 14.197943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7246.0782 | 0.8 | 1.772 / 50 | element 1, asphere |
| 2 | 9.7663 | 3.7747 | air | asphere |
| 3 | 15.6104 | 1.7513 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 23.5999 | d4 | air | asphere |
| 5 | 10.995 | 2.3288 | 1.69385 / 53.1 | element 3, asphere |
| 6 | -46.8423 | 1.3964 | air | asphere |
| 7 | infinity | 2 | air | stop |
| 8 | 81.4773 | 0.4 | 1.85026 / 32.3 | element 4 |
| 9 | 6.7896 | 2.7225 | 1.497 / 81.6 | element 5 |
| 10 | -14.4341 | 0.5 | air |  |
| 11 | -52.8635 | 1.1801 | 1.81 / 41 | element 6, asphere |
| 12 | -21.5583 | 0.3 | 1.48749 / 70.4 | element 7 |
| 13 | 46.4487 | d13 | air |  |
| 14 | 1000 | 0.6 | 1.772 / 50 | element 8, asphere |
| 15 | 15.4545 | d15 | air | asphere |
| 16 | 38.4791 | 3.7171 | 1.854 / 40.4 | element 9, asphere |
| 17 | -48.718 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.069E-04 | -1.23164E-06 | 3.36463E-09 | 8.54528E-13 |
| 2 | 0 | -5.29613E-05 | 1.38564E-06 | -2.42278E-08 | -9.75451E-11 |
| 3 | 0 | -2.7182E-04 | 1.40876E-06 | 0 | 0 |
| 4 | 0 | -2.56009E-04 | 1.0032E-06 | 0 | 0 |
| 5 | 0 | -6.09544E-05 | -5.78175E-08 | 0 | 0 |
| 6 | 0 | 7.98019E-05 | -3.37082E-07 | 1.48113E-08 | -2.44475E-10 |
| 11 | 0 | -1.28683E-05 | -7.75752E-07 | 1.15009E-07 | -3.34531E-09 |
| 14 | 0 | -1.94531E-04 | 2.03325E-08 | 0 | 0 |
| 15 | 0 | -1.89186E-04 | 6.83816E-08 | 0 | 0 |
| 16 | 0 | -2.43333E-05 | 2.10209E-07 | -1.20236E-09 | 3.61521E-12 |
| 17 | 0 | -3.55533E-05 | 1.46031E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5973 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.2052 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.5304 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.7083 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
