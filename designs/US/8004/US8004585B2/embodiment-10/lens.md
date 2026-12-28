# Zoom lens, 15 elements, 14.4 to 43.971 mm, f/3.61 to 5.34

- lens: US8004585B2/embodiment-10
- source: US8004585B2
- example: Embodiment 10, TABLE-US-00038 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 43.971
- f_number: 3.61 to 5.34
- half_field_deg: 40.41 to 13.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and one aspheric surface. The focal length is 14.4
to 43.971 mm at f/3.61 to 5.34, with a half field of 40.41 to 13.78 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 3.60857 | 40.4086 | 0.5 | 3.4709 | 11.8734 | 20.865127 |
| 2 | 25.1644 | 4.53853 | 23.7802 | 9.2699 | 2.7585 | 6.559 | 28.174066 |
| 3 | 43.971 | 5.34109 | 13.7807 | 18.8608 | 3.8709 | 2.6 | 36.354787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.7502 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 23.3165 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 23.3165 | 7.5379 | 1.8042 / 46.5 | element 3 |
| 4 | 167.7501 | d4 | air |  |
| 5 | 42.9151 | 0.7 | 1.883 / 40.8 | element 4 |
| 6 | 9.0375 | 4.4998 | air |  |
| 7 | -75.2354 | 0.7 | 1.8042 / 46.5 | element 5 |
| 8 | 22.0197 | 0.15 | air |  |
| 9 | 14.9686 | 3.063 | 1.84666 / 23.8 | element 6 |
| 10 | -72.1031 | d10 | air |  |
| 11 | -19.9718 | 0.8 | 1.8042 / 46.5 | element 7 |
| 12 | -130.6187 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | -106.1096 | 1.3496 | 1.8042 / 46.5 | element 8 |
| 15 | -42.0118 | 0.15 | air |  |
| 16 | 14.2324 | 3.0212 | 1.73636 / 53.7 | element 9 |
| 17 | -15.8985 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -15.8985 | 0.8637 | 1.82815 / 30 | element 11 |
| 19 | 140.7742 | 6.4549 | air |  |
| 20 | 50.6385 | 0.8 | 1.62041 / 60.3 | element 12 |
| 21 | 25.6381 | 2.1144 | air |  |
| 22 | 16.8812 | 4.9527 | 1.51443 / 63.3 | element 13, asphere |
| 23 | -8.036 | 0.01 | 1.56732 / 42.8 | element 14 |
| 24 | -8.036 | 0.8 | 1.77823 / 48.9 | element 15 |
| 25 | -32.9473 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 2.89522 | -1.2855E-04 | -1.62009E-07 | -5.76957E-09 | 2.5561E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00038 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.86496 | mm | 0.0835 | printed | TABLE-US-00038 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4086 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00038 or the text next to it |
| f_2 | focal length | position 2 | 25.1644 | mm | 0.101 | printed | TABLE-US-00038 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.17383 | mm | 0.113 | printed | TABLE-US-00038 or the text next to it |
| f_3 | focal length | position 3 | 43.971 | mm | 0.176 | printed | TABLE-US-00038 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.35448 | mm | 0.145 | printed | TABLE-US-00038 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
