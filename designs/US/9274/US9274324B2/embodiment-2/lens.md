# Zoom lens, 13 elements, 5.976 to 23.901 mm, f/1.44 to 2.28

- lens: US9274324B2/embodiment-2
- source: US9274324B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.976 to 23.901
- f_number: 1.44 to 2.28
- half_field_deg: 37.23 to 10.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 13 elements and 7 aspheric surfaces. The focal length is
5.976 to 23.901 mm at f/1.44 to 2.28, with a half field of 37.23 to 10.16 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9757 | 1.44221 | 37.2339 | 0.5 | 19.9474 | 4.268 | 1.2804 |
| 2 | 11.9349 | 1.74828 | 20.5966 | 4.4699 | 7.4873 | 7.1562 | 2.7091 |
| 3 | 23.9013 | 2.2775 | 10.1558 | 7.8973 | 0.15 | 14.6481 | 3.2971 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.769 | 4.567 | 1.618 / 63.4 | element 1 |
| 2 | 101.98 | d2 | air |  |
| 3 | 75.519 | 0.75 | 1.73417 / 52.8 | element 2, asphere |
| 4 | 8.365 | 5.339 | air | asphere |
| 5 | -22.156 | 1 | 1.64347 / 60 | element 3 |
| 6 | 22.714 | 0.15 | air |  |
| 7 | 18.533 | 1.877 | 1.99 / 19 | element 4 |
| 8 | 48.21 | d8 | air |  |
| 9 | 13.319 | 2.103 | 1.93161 / 26.3 | element 5, asphere |
| 10 | 421.968 | 0.609 | air |  |
| 11 | 11.64 | 2.058 | 1.71885 / 54.4 | element 6 |
| 12 | 166.583 | 0.5 | 1.97554 / 19.2 | element 7 |
| 13 | 9.267 | 2.025 | air |  |
| 14 | infinity | 0.943 | air | stop |
| 15 | 163.986 | 1 | 1.95594 / 19.5 | element 8 |
| 16 | 19.803 | 0.854 | air |  |
| 17 | 13.299 | 2.555 | 1.72082 / 54.2 | element 9, asphere |
| 18 | -20.32 | d18 | air | asphere |
| 19 | 51.026 | 1.122 | 1.883 / 40.8 | element 10, asphere |
| 20 | 119.387 | 0.15 | air |  |
| 21 | 23.094 | 0.5 | 1.487 / 82 | element 11 |
| 22 | 10.718 | 1.381 | 1.95747 / 22.3 | element 12 |
| 23 | 20.511 | d23 | air |  |
| 24 | 16.24 | 0.75 | 1.6355 / 23.9 | element 13 |
| 25 | 12.702 | 3.53508 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.54026E-05 | 3.97336E-07 | -2.54627E-09 | 4.89705E-12 |
| 4 | 0 | -2.68846E-05 | -8.56347E-08 | 1.86289E-10 | 1.95052E-10 |
| 9 | 0.54397 | -7.61924E-05 | -6.53856E-07 | 4.24068E-09 | -9.15692E-11 |
| 17 | 0 | -1.91518E-04 | -2.76028E-07 | 1.96711E-08 | 0 |
| 18 | 0 | -7.00488E-05 | -4.07578E-07 | 1.22831E-08 | 1.75685E-10 |
| 19 | 0 | -5.9384E-05 | 5.44141E-07 | 0 | 0 |
| 25 | 0 | -5.63299E-05 | -7.13263E-07 | 2.06193E-07 | -5.49513E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9757 | mm | 0.0239 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.53508 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.2339 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.9349 | mm | 0.0477 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.53508 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.5966 deg, position 2 | 4.27 | mm | 0.0854 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.9013 | mm | 0.0956 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.53508 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.1558 deg, position 3 | 4.27 | mm | 0.0854 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image.
- **Doubtful value** `bf_2` (calculated 3.55147): one design BF 3.53508 is printed for all
  positions; paraxial focus at position 2 is 3.5515.
- **Doubtful value** `bf_3` (calculated 3.51971): one design BF for all positions; paraxial focus at
  position 3 is 3.5197.
