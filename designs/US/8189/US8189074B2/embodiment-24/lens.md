# Zoom lens, 12 elements, 14.359 to 43.467 mm, f/3.6 to 5.75

- lens: US8189074B2/embodiment-24
- source: US8189074B2
- example: Embodiment 24, TABLE-US-00094 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.359 to 43.467
- f_number: 3.6 to 5.75
- half_field_deg: 40.81 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 12 elements and 3 aspheric surfaces. The focal length is 14.359
to 43.467 mm at f/3.6 to 5.75, with a half field of 40.81 to 14 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.3587 | 3.60081 | 40.8109 | 23.5922 | 2.46 | 2.8 | 10.1976 | 14.943431 |
| 2 | 24.4033 | 4.70042 | 24.5445 | 9.5594 | 3.2254 | 8.7329 | 7.6335 | 19.131368 |
| 3 | 43.467 | 5.75085 | 14.0042 | 1.5003 | 2.725 | 20.5297 | 2 | 25.237675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.172 | 1.1 | 1.84337 / 40.7 | element 1 |
| 2 | 13.1338 | 5.9577 | air |  |
| 3 | -98.4934 | 0.8 | 1.8042 / 46.5 | element 2 |
| 4 | 23.8129 | 0.5433 | air |  |
| 5 | 19.946 | 2.4726 | 1.94595 / 18 | element 3 |
| 6 | 48.0508 | d6 | air |  |
| 7 | 13.2689 | 5 | 1.78964 / 41.9 | element 4, asphere |
| 8 | 16.1309 | d8 | air | asphere |
| 9 | 16.6639 | 0.7 | 1.93637 / 19.8 | element 5 |
| 10 | 9.4905 | 0.01 | 1.56732 / 42.8 | element 6 |
| 11 | 9.4905 | 2.6473 | 1.72916 / 54.7 | element 7 |
| 12 | -82.7418 | 0.712 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -52.6165 | 0.6 | 1.80621 / 32.4 | element 8 |
| 15 | 12.0322 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 12.0322 | 2.0004 | 1.84666 / 23.8 | element 10 |
| 17 | 40.336 | d17 | air |  |
| 18 | 25.9978 | 4.1177 | 1.70226 / 48.7 | element 11 |
| 19 | -15.8915 | 1.6043 | air | asphere |
| 20 | -13.3578 | 0.8 | 1.8042 / 46.5 | element 12 |
| 21 | -69.4692 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 5.27752E-05 | 2.49201E-07 | 2.40244E-09 | 6.33394E-12 |
| 8 | 0 | 1.49695E-04 | 6.31479E-07 | 2.46035E-08 | -7.51934E-11 |
| 19 | 0 | 2.04195E-05 | 2.02892E-07 | -5.02541E-09 | 3.22068E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3587 | mm | 0.0574 | printed | TABLE-US-00094 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.94397 | mm | 0.0598 | printed | TABLE-US-00094 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8109 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00094 or the text next to it |
| f_2 | focal length | position 2 | 24.4033 | mm | 0.0976 | printed | TABLE-US-00094 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.13216 | mm | 0.0765 | printed | TABLE-US-00094 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.5445 deg, position 2 | 11 | mm | 0.22 | printed | TABLE-US-00094 or the text next to it |
| f_3 | focal length | position 3 | 43.467 | mm | 0.174 | printed | TABLE-US-00094 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.23902 | mm | 0.101 | printed | TABLE-US-00094 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.0042 deg, position 3 | 11 | mm | 0.22 | printed | TABLE-US-00094 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
