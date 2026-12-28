# Zoom lens, 11 elements, 4.55 to 81 mm, f/3.6 to 6

- lens: US8675278B2/embodiment-4
- source: US8675278B2
- example: Numerical Embodiment 4, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 81
- f_number: 3.6 to 6
- half_field_deg: 43.9 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 8 aspheric surfaces. The focal length is 4.55 to 81 mm at f/3.6 to 6, with a half field
of 43.9 to 2.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.6 | 43.9 | 0.411 | 16.092 | 6.054 | 3.621 | 0.59328 |
| 2 | 19 | 5 | 11.4 | 15.525 | 5.568 | 9.728 | 8.974 | 0.596906 |
| 3 | 81 | 6 | 2.9 | 27.677 | 0.9 | 18.899 | 2.381 | 0.605283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.694 | 0.9 | 2.00069 / 25.5 | element 1 |
| 2 | 25.793 | 0.19 | air |  |
| 3 | 26.182 | 3.385 | 1.4586 / 90.2 | element 2 |
| 4 | -497.744 | 0.1 | air |  |
| 5 | 27.942 | 2.258 | 1.59282 / 68.6 | element 3 |
| 6 | 104.78 | d6 | air |  |
| 7 | 46.389 | 0.7 | 1.85135 / 40.1 | element 4, asphere |
| 8 | 5.509 | 2.609 | air |  |
| 9 | -18.124 | 0.7 | 1.755 / 52.3 | element 5 |
| 10 | 12.195 | 0.1 | air |  |
| 11 | 9.172 | 1.447 | 2.00272 / 19.3 | element 6, asphere |
| 12 | 34.882 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 5.498 | 2.13 | 1.497 / 81.6 | element 7, asphere |
| 15 | -14.126 | 0.1 | air | asphere |
| 16 | 5.493 | 0.943 | 1.5168 / 64.2 | element 8 |
| 17 | 6.501 | 0.5 | 2.00069 / 25.5 | element 9 |
| 18 | 3.992 | d18 | air |  |
| 19 | 13.349 | 2.402 | 1.54358 / 55.7 | element 10, asphere |
| 20 | -11.443 | 0.1 | air | asphere |
| 21 | -13.724 | 0.7 | 1.60641 / 27.2 | element 11, asphere |
| 22 | 412.266 | d22 | air |  |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.56 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 6.047E-05 | -3.864E-06 | 2.593E-08 | 0 |
| 11 | 0 | -2.791E-04 | -3.907E-05 | 2.124E-06 | -3.542E-08 |
| 12 | 0 | -1.49E-04 | -4.416E-05 | 2.706E-06 | -5.9E-08 |
| 14 | -1 | -2.402E-06 | 6.571E-06 | 1.235E-06 | -1.932E-07 |
| 15 | 0 | 2.516E-04 | 2.655E-05 | -2.084E-06 | 0 |
| 19 | 0 | -2.113E-04 | 4.6E-05 | -3.84E-06 | 8.524E-08 |
| 20 | 0 | 2.789E-03 | -1.753E-04 | 1.696E-06 | 6.986E-08 |
| 21 | 0 | 2.649E-03 | -1.939E-04 | 4.541E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.9 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0095 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.4 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 81 | mm | 0.324 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0405 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.9 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_3` (calculated 4.19472): the printed height may be that of the image
  sensor, or a rounded field angle.
