# Zoom lens, 14 elements, 14.405 to 43.972 mm, f/3.61 to 5.44

- lens: US8004585B2/embodiment-3
- source: US8004585B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.405 to 43.972
- f_number: 3.61 to 5.44
- half_field_deg: 40.53 to 14.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and one aspheric surface. The focal length is
14.405 to 43.972 mm at f/3.61 to 5.44, with a half field of 40.53 to 14.06 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4045 | 3.60886 | 40.5307 | 0.5 | 2.4989 | 10.1759 | 15.176671 |
| 2 | 25.1613 | 4.78574 | 24.4885 | 3.4867 | 2.3529 | 4.2462 | 26.868589 |
| 3 | 43.9722 | 5.43549 | 14.0613 | 15.3708 | 3.0325 | 1.6 | 33.356076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.7506 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 20.7789 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 20.7789 | 6.159 | 1.8042 / 46.5 | element 3 |
| 4 | 120.4146 | d4 | air |  |
| 5 | 37.6008 | 0.7 | 1.883 / 40.8 | element 4 |
| 6 | 8.726 | 4.7088 | air |  |
| 7 | -55.8248 | 0.7 | 1.8042 / 46.5 | element 5 |
| 8 | 20.7217 | 0.15 | air |  |
| 9 | 14.4154 | 3.2277 | 1.84666 / 23.8 | element 6 |
| 10 | -49.2105 | d10 | air |  |
| 11 | -17.4717 | 0.8 | 1.8042 / 46.5 | element 7 |
| 12 | -253.9015 | d12 | air |  |
| 13 | -169.6666 | 1.5282 | 1.72916 / 54.7 | element 8 |
| 14 | -27.8326 | 3 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 11.1103 | 3.2056 | 1.61016 / 60.9 | element 9 |
| 17 | -17.8446 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -17.8446 | 0.9161 | 1.83802 / 26.3 | element 11 |
| 19 | -678.7226 | 8.2164 | air |  |
| 20 | 29.0957 | 2.2645 | 1.48749 / 70.4 | element 12, asphere |
| 21 | -15.6246 | 0.8528 | air |  |
| 22 | -9.2556 | 0.8 | 1.80477 / 45.9 | element 13 |
| 23 | 93.9259 | 1.8292 | air |  |
| 24 | 30.397 | 3.2749 | 1.58369 / 40 | element 14 |
| 25 | -26.565 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -9.31373E-05 | -8.61821E-07 | 1.81544E-08 | -1.10493E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4045 | mm | 0.0576 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.17729 | mm | 0.0607 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5307 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 25.1613 | mm | 0.101 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.86964 | mm | 0.107 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 43.9722 | mm | 0.176 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.35743 | mm | 0.133 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
