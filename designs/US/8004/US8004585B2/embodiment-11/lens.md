# Zoom lens, 15 elements, 14.402 to 43.976 mm, f/3.61 to 5.62

- lens: US8004585B2/embodiment-11
- source: US8004585B2
- example: Embodiment 11, TABLE-US-00042 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.402 to 43.976
- f_number: 3.61 to 5.62
- half_field_deg: 40.45 to 13.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and one aspheric surface. The focal length is
14.402 to 43.976 mm at f/3.61 to 5.62, with a half field of 40.45 to 13.78 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4015 | 3.60574 | 40.4525 | 1.1532 | 3.4367 | 14.1454 | 17.566007 |
| 2 | 25.165 | 4.61537 | 23.6345 | 11.2057 | 3.1363 | 7.3388 | 25.566552 |
| 3 | 43.976 | 5.61571 | 13.779 | 22.2817 | 3.8367 | 2.6 | 35.567755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.6707 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.7364 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 29.7364 | 5.6985 | 1.8042 / 46.5 | element 3 |
| 4 | 366.8385 | d4 | air |  |
| 5 | 47.7619 | 0.7 | 1.883 / 40.8 | element 4 |
| 6 | 9.8064 | 4.4227 | air |  |
| 7 | -66.6827 | 0.7 | 1.8042 / 46.5 | element 5 |
| 8 | 26.9971 | 0.15 | air |  |
| 9 | 16.9362 | 3.0429 | 1.84666 / 23.8 | element 6 |
| 10 | -71.1062 | d10 | air |  |
| 11 | -21.7062 | 0.8 | 1.8042 / 46.5 | element 7 |
| 12 | -77.4844 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | -641.2228 | 1.478 | 1.8042 / 46.5 | element 8 |
| 15 | -37.8506 | 0.15 | air |  |
| 16 | 15.4941 | 2.7994 | 1.7433 / 49.2 | element 9 |
| 17 | -23.0858 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -23.0858 | 3.3007 | 1.80518 / 25.5 | element 11 |
| 19 | 48.9539 | 4.7537 | air |  |
| 20 | 209.6631 | 0.8 | 1.5168 / 64.2 | element 12 |
| 21 | 35.6814 | 5.0607 | air |  |
| 22 | 16.9391 | 5.6078 | 1.51443 / 63.3 | element 13, asphere |
| 23 | -8.6384 | 0.01 | 1.56732 / 42.8 | element 14 |
| 24 | -8.6384 | 0.8 | 1.7433 / 49.2 | element 15 |
| 25 | -56.3988 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 2.91946 | -1.15818E-04 | -3.30944E-07 | -5.69984E-10 | -9.08042E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4015 | mm | 0.0576 | printed | TABLE-US-00042 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.56606 | mm | 0.0703 | printed | TABLE-US-00042 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4525 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00042 or the text next to it |
| f_2 | focal length | position 2 | 25.165 | mm | 0.101 | printed | TABLE-US-00042 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.56657 | mm | 0.102 | printed | TABLE-US-00042 or the text next to it |
| f_3 | focal length | position 3 | 43.976 | mm | 0.176 | printed | TABLE-US-00042 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.5677 | mm | 0.142 | printed | TABLE-US-00042 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
