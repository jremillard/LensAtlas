# Zoom lens, 18 elements, 17.5 to 48 mm, f/2.88

- lens: US8154806B2/embodiment-3
- source: US8154806B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 48
- f_number: 2.88
- half_field_deg: 39.65 to 16.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 18 elements and 3 aspheric surfaces. The focal length is 17.5 to 48 mm at f/2.88, with
a half field of 39.65 to 16.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 2.88 | 39.645 | 2.76 | 13.11 | 6.39 | 38.699771 |
| 2 | 29.5 | 2.88 | 26.175 | 10.49 | 4.54 | 2.84 | 52.782246 |
| 3 | 48 | 2.88 | 16.81 | 23.12 | 0.81 | 1.22 | 61.919018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.626 | 0.1 | 1.6977 / 20.1 | element 1, asphere |
| 2 | 98.401 | 4 | 1.755 / 71.5 | element 2 |
| 3 | 1062.815 | 0.2 | air |  |
| 4 | 48.518 | 5.5 | 1.755 / 71.5 | element 3 |
| 5 | 99.861 | d5 | air |  |
| 6 | 155.814 | 0.2 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 80.988 | 1.2 | 1.7859 / 44.2 | element 5 |
| 8 | 12.294 | 5.8 | air |  |
| 9 | -29.561 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 49.465 | 0.5 | air |  |
| 11 | 33.375 | 4.1 | 1.7552 / 27.5 | element 7 |
| 12 | -33.9 | 1.4 | air |  |
| 13 | -18.309 | 1 | 1.83481 / 42.7 | element 8 |
| 14 | 608.453 | 3 | 1.7552 / 27.5 | element 9 |
| 15 | -37.722 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 34.558 | 5 | 1.52249 / 59.8 | element 10 |
| 18 | -31.388 | 0.2 | air |  |
| 19 | 28.621 | 3.6 | 1.48749 / 70.2 | element 11 |
| 20 | 114.17 | 2.8 | air |  |
| 21 | -26.157 | 1 | 1.834 / 37.2 | element 12 |
| 22 | -202.899 | d22 | air |  |
| 23 | 154.631 | 3.2 | 1.48749 / 70.2 | element 13 |
| 24 | -79.415 | 0.3 | 1.52421 / 51.4 | element 14 |
| 25 | -76.02 | 2.5 | air | asphere |
| 26 | -68.926 | 3.2 | 1.48749 / 70.2 | element 15 |
| 27 | -23.943 | 0.2 | air |  |
| 28 | -73.9 | 1 | 1.834 / 37.2 | element 16 |
| 29 | 42.207 | 5.8 | 1.497 / 81.5 | element 17 |
| 30 | -29.482 | 0.2 | air |  |
| 31 | -130.6 | 4.1 | 1.48749 / 70.2 | element 18 |
| 32 | -36.179 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.10395 | 4.12044E-07 | -3.56056E-10 | 1.84091E-13 | 1.11807E-16 |
| 6 | -30.4232 | 3.47459E-05 | -1.09054E-07 | 3.15972E-10 | -3.5783E-13 |
| 25 | -5.48186 | 3.27761E-05 | -9.01837E-10 | -2.25561E-10 | 6.4219E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 29.5 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
