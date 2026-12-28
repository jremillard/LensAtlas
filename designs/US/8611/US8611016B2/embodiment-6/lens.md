# Zoom lens, 16 elements, 46.349 to 169.747 mm, f/4.12 to 5.77

- lens: US8611016B2/embodiment-6
- source: US8611016B2
- example: Embodiment 6, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.349 to 169.747
- f_number: 4.12 to 5.77
- half_field_deg: 13.41 to 3.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 46.349
to 169.747 mm at f/4.12 to 5.77, with a half field of 13.41 to 3.64 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d19 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46.3493 | 4.12022 | 13.4101 | 1 | 5.3504 | 29.1399 | 8.3176 | 8.4469 | 16.959503 |
| 2 | 88.6883 | 5.25319 | 6.8484 | 16.8403 | 5.209 | 13.441 | 9.5926 | 7.1719 | 16.958778 |
| 3 | 169.7469 | 5.7681 | 3.6392 | 31.1023 | 3.3881 | 1 | 3.1 | 13.6646 | 16.956635 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.8718 | 1 | 1.80518 / 25.5 | element 1 |
| 2 | 42.076 | 5.0071 | 1.497 / 81.6 | element 2 |
| 3 | -430.7957 | 0.15 | air |  |
| 4 | 56.9437 | 3.3693 | 1.48749 / 70.4 | element 3 |
| 5 | -1501.2582 | d5 | air |  |
| 6 | 480.8986 | 0.9 | 1.8061 / 33.3 | element 4 |
| 7 | 15.4702 | 2.1958 | 1.94595 / 18 | element 5 |
| 8 | 29.1904 | d8 | air |  |
| 9 | -32.6945 | 0.7 | 1.62041 / 60.3 | element 6 |
| 10 | 268.8343 | d10 | air |  |
| 11 | 18.8613 | 4.1011 | 1.7143 / 38.9 | element 7, asphere |
| 12 | -243.2593 | 1.5 | air | asphere |
| 13 | infinity | 1.5179 | air | stop |
| 14 | 114.1109 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 13.4202 | 3.8404 | 1.497 / 81.6 | element 9 |
| 16 | 207.0492 | 6.5947 | air |  |
| 17 | 22.8725 | 3.8694 | 1.5067 / 70.5 | element 10, asphere |
| 18 | -25.5727 | 0.8 | 1.80518 / 25.5 | element 11 |
| 19 | -33.552 | d19 | air |  |
| 20 | 20.8758 | 0.6 | 1.83481 / 42.7 | element 12 |
| 21 | 12.7487 | 3.6452 | air |  |
| 22 | -35.3373 | 0.6 | 1.7725 / 49.6 | element 13 |
| 23 | 19.8557 | 2.9965 | 1.76182 / 26.6 | element 14 |
| 24 | -45.8844 | 0.15 | air |  |
| 25 | 50.6575 | 0.8149 | 1.7725 / 49.6 | element 15 |
| 26 | 18.8776 | d26 | air |  |
| 27 | 17.4788 | 3.1995 | 1.5168 / 64.2 | element 16 |
| 28 | 29.6952 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -1.03291E-05 | -1.0382E-08 |
| 12 | 0 | 3.42299E-06 | 1.28109E-08 |
| 17 | 0 | -2.26941E-05 | 6.90506E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3493 | mm | 0.185 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.96 | mm | 0.0678 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4101 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 88.6883 | mm | 0.355 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.96 | mm | 0.0678 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8484 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 169.7469 | mm | 0.679 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.96 | mm | 0.0849 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.6392 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
