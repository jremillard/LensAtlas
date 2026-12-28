# Zoom lens, 12 elements, 24.72 to 67.9 mm, f/4.1

- lens: US9042030B2/embodiment-3
- source: US9042030B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4.1
- half_field_deg: 42.42 to 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 9 aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4.1, with a half field
of 42.42 to 16.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.1 | 42.42 | 0.8 | 22.44 | 5.86 | 5.58 | 22.065575 |
| 2 | 47 | 4.1 | 23.61 | 15.69 | 7.35 | 3.59 | 7.84 | 35.911967 |
| 3 | 67.9 | 4.1 | 16.7 | 26.16 | 2.16 | 2 | 9.44 | 45.746766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.18 | 1.9 | 1.84666 / 23.78 | element 1 |
| 2 | 44.43 | 9.83 | 1.618 / 63.39 | element 2 |
| 3 | 820.41 | d3 | air |  |
| 4 | 373.87 | 1.2 | 1.88202 / 37.22 | element 3, asphere |
| 5 | 16.47 | 7.88 | air | asphere |
| 6 | -79.42 | 0.8 | 1.7725 / 49.62 | element 4 |
| 7 | 557.23 | 0.4 | air |  |
| 8 | 38.58 | 3.8 | 1.94595 / 17.98 | element 5 |
| 9 | 260.63 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 24.33 | 2.18 | 1.88202 / 37.22 | element 6, asphere |
| 12 | 60.38 | 2.84 | air | asphere |
| 13 | 286.45 | 1.74 | 1.7725 / 49.47 | element 7 |
| 14 | -80.58 | 3.4 | air | asphere |
| 15 | -38.17 | 0.9 | 1.7552 / 27.53 | element 8 |
| 16 | 15.33 | 4.73 | 1.497 / 81.61 | element 9 |
| 17 | -47.62 | 3.36 | air |  |
| 18 | 38.52 | 5.32 | 1.73077 / 40.5 | element 10, asphere |
| 19 | -27.97 | d19 | air | asphere |
| 20 | 134.26 | 0.8 | 1.7725 / 49.47 | element 11, asphere |
| 21 | 24.5 | d21 | air | asphere |
| 22 | -600.62 | 2 | 1.48749 / 70.44 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 9.399 | 5.0545E-06 | -1.9085E-08 | 1.4671E-11 | 1.2449E-14 |
| 5 | 0 | -2.643E-06 | 6.2786E-09 | -1.484E-10 | -9.8534E-13 |
| 11 | 0 | -1.7333E-06 | -4.3031E-07 | 5.3145E-09 | -1.9092E-11 |
| 12 | 0 | 1.3809E-06 | -5.7456E-07 | 7.7232E-09 | -3.1256E-11 |
| 14 | 0 | -6.4561E-07 | 1.9499E-07 | -3.0532E-09 | 1.6155E-11 |
| 18 | 0 | -2.0025E-05 | 6.1888E-08 | -7.0364E-10 | 4.4094E-13 |
| 19 | 0 | 1.5915E-06 | 5.6216E-08 | -1.0189E-09 | 1.1571E-12 |
| 20 | 0 | -2.7694E-06 | 1.7991E-07 | -3.24E-09 | 1.305E-11 |
| 21 | 0 | -3.7192E-06 | 1.0869E-07 | -2.4497E-09 | 1.009E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.95 | mm | 0.0878 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 47 | mm | 0.188 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.79 | mm | 0.143 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.74 | mm | 0.183 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The telephoto half field is printed as 6.70, read as 16.7.
- **Doubtful value** `bf_1` (calculated 22.0656): the printed Bf 21.95 is not reproduced by the
  printed table (22.07); rows read correctly.
