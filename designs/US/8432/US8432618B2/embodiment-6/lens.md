# Zoom lens, 11 elements, 4.752 to 82.796 mm, f/2.92 to 4.73

- lens: US8432618B2/embodiment-6
- source: US8432618B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.752 to 82.796
- f_number: 2.92 to 4.73
- half_field_deg: 38.8 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.752 to 82.796 mm at f/2.92 to
4.73, with a half field of 38.8 to 2.47 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7524 | 2.92211 | 38.7987 | 0.6 | 28.3436 | 5.6902 | 5.6395 | 0.930947 |
| 2 | 30.0086 | 3.79007 | 6.8504 | 21.504 | 4.4919 | 6.6609 | 13.4015 | 0.910535 |
| 3 | 82.7959 | 4.7272 | 2.4693 | 29.6351 | 2.1 | 20.9512 | 3.3997 | 0.910767 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.65528 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 33.98422 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -415.8793 | 0.15 | air |  |
| 4 | 29.08477 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 70.97887 | d5 | air |  |
| 6 | 191.1603 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 7.39397 | 4 | air | asphere |
| 8 | -31.80553 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 14.06302 | 0.8557 | air |  |
| 10 | 14.7353 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | 284.213 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.37055 | 2 | 1.497 / 81.6 | element 7 |
| 14 | 95.78405 | 2.6 | air |  |
| 15 | 13.84957 | 1.7 | 1.85135 / 40.1 | element 8, asphere |
| 16 | -10.30116 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | 9.5805 | d17 | air |  |
| 18 | 16.54933 | 2.9 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -12.79538 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -54.32977 | d20 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.89832E-05 | -3.03781E-07 | -5.85454E-09 | 3.96602E-11 |
| 7 | 0 | 5.79983E-05 | -1.94402E-06 | 2.07079E-07 | -4.5243E-09 |
| 15 | 0 | -5.26852E-04 | -1.26992E-05 | -6.9098E-07 | 4.33611E-09 |
| 18 | 0 | -9.06513E-06 | 1.64133E-06 | -2.22798E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7524 | mm | 0.019 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.93105 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.7987 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 30.0086 | mm | 0.12 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.91089 | mm | 0.015 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 82.7959 | mm | 0.331 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.91195 | mm | 0.0414 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
