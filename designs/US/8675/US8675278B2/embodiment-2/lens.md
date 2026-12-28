# Zoom lens, 12 elements, 4.3 to 81 mm, f/3.6 to 6

- lens: US8675278B2/embodiment-2
- source: US8675278B2
- example: Numerical Embodiment 2, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 81
- f_number: 3.6 to 6
- half_field_deg: 45.5 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 12
elements and 7 aspheric surfaces. The focal length is 4.3 to 81 mm at f/3.6 to 6, with a half field
of 45.5 to 2.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 3.6 | 45.5 | 0.3 | 16.091 | 5.322 | 4.218 | 0.589227 |
| 2 | 19 | 5.1 | 11.5 | 15.673 | 4.829 | 8.344 | 10.574 | 0.58976 |
| 3 | 81 | 6 | 2.9 | 27.842 | 0.9 | 18.769 | 2.18 | 0.587239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.562 | 0.85 | 2.001 / 29.1 | element 1 |
| 2 | 27.073 | 0.25 | air |  |
| 3 | 28.703 | 3.2 | 1.4586 / 90.2 | element 2 |
| 4 | -397.212 | 0.1 | air |  |
| 5 | 24.461 | 2.75 | 1.59282 / 68.6 | element 3 |
| 6 | 152.531 | d6 | air |  |
| 7 | 192.68 | 0.7 | 1.83481 / 42.7 | element 4 |
| 8 | 5.175 | 2.6 | air |  |
| 9 | -32.628 | 0.7 | 1.755 / 52.3 | element 5 |
| 10 | 7.453 | 0.1 | air |  |
| 11 | 7.353 | 1.92 | 1.82115 / 24.1 | element 6, asphere |
| 12 | -1000 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 7.563 | 1.28 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -56.223 | 0.1 | air | asphere |
| 16 | 6.985 | 1.6 | 1.48749 / 70.4 | element 8 |
| 17 | -17.726 | 0.65 | 2.00069 / 25.5 | element 9 |
| 18 | -39.42 | 0.1 | air |  |
| 19 | 7.924 | 0.6 | 1.91082 / 35.2 | element 10 |
| 20 | 4.195 | d20 | air |  |
| 21 | 13.29 | 2.46 | 1.54358 / 55.7 | element 11, asphere |
| 22 | -12.965 | 0.1 | air | asphere |
| 23 | -11.488 | 0.7 | 1.60641 / 27.2 | element 12, asphere |
| 24 | -46.28 | d24 | air |  |
| 25 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.56 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.412E-05 | -3.369E-06 | -1.196E-07 | -2.525E-09 |
| 12 | 0 | -1.891E-04 | -1.545E-06 | -2.66E-07 | 0 |
| 14 | -1 | -6.681E-05 | 1.573E-05 | -2.463E-06 | -8.772E-08 |
| 15 | 0 | 1.404E-05 | 2.323E-05 | -3.687E-06 | 0 |
| 21 | 0 | -1.759E-04 | 3.094E-05 | -2.478E-06 | 6.587E-08 |
| 22 | 0 | 9.488E-04 | -5.478E-05 | -1.253E-06 | 7.19E-08 |
| 23 | 0 | 1.048E-03 | -7.612E-05 | 1.25E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0095 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.5 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 81 | mm | 0.324 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0405 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.9 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_3` (calculated 4.2053): the printed height may be that of the image sensor,
  or a rounded field angle.
