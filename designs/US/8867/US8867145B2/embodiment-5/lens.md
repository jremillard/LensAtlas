# Zoom lens, 12 elements, 14.422 to 43.654 mm, f/3.62 to 5.88

- lens: US8867145B2/embodiment-5
- source: US8867145B2
- example: Embodiment 5, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.422 to 43.654
- f_number: 3.62 to 5.88
- half_field_deg: 39.77 to 13.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus, and camera system". It has 12 elements and 2 aspheric surfaces. The focal length is
14.422 to 43.654 mm at f/3.62 to 5.88, with a half field of 39.77 to 13.69 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4217 | 3.62324 | 39.7747 | 0.4 | 3.1446 | 12.8594 | 17.023763 |
| 2 | 25.0911 | 4.49954 | 23.7186 | 8.4039 | 3.1955 | 5.692 | 26.356663 |
| 3 | 43.654 | 5.88048 | 13.686 | 22.9412 | 4.1494 | 1.7884 | 34.379336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.6504 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 31.6119 | 7.0131 | 1.713 / 53.9 | element 2 |
| 3 | 397.3984 | d3 | air |  |
| 4 | 43.4649 | 0.7 | 1.713 / 53.9 | element 3 |
| 5 | 9.0031 | 6.1627 | air |  |
| 6 | -29.8621 | 0.7 | 1.713 / 53.9 | element 4 |
| 7 | 41.4587 | 0.15 | air |  |
| 8 | 18.6981 | 3.5165 | 1.80518 / 25.5 | element 5 |
| 9 | -46.6421 | d9 | air |  |
| 10 | -28.9719 | 0.7 | 1.834 / 37.3 | element 6 |
| 11 | 169.5301 | d11 | air |  |
| 12 | 79.9227 | 1.6224 | 1.618 / 63.4 | element 7 |
| 13 | -38.8392 | 1.3 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 17.8924 | 2.1178 | 1.713 / 53.9 | element 8 |
| 16 | -27.8422 | 0.7 | 1.80518 / 25.5 | element 9 |
| 17 | 60.1352 | 7.2 | air |  |
| 18 | infinity | 6.0389 | air |  |
| 19 | 22.1889 | 1.2 | 1.52996 / 55.9 | element 10, asphere |
| 20 | 22.3078 | 0.8 | air | asphere |
| 21 | 17.0325 | 4.9109 | 1.51823 / 59 | element 11 |
| 22 | -12.2321 | 0.7 | 1.713 / 53.9 | element 12 |
| 23 | 271.5173 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 3.31973E-05 | -2.45043E-06 | 5.5124E-08 | -2.25928E-10 |
| 20 | 0 | 8.10984E-05 | -2.10215E-06 | 3.77361E-08 | -3.9027E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4217 | mm | 0.0577 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.0239 | mm | 0.0681 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7747 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 25.0911 | mm | 0.1 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.35686 | mm | 0.105 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 43.654 | mm | 0.175 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.37962 | mm | 0.138 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
