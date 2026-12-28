# Zoom lens, 11 elements, 4.749 to 91.7 mm, f/2.91 to 4.58

- lens: US8064144B2/table-13
- source: US8064144B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.749 to 91.7
- f_number: 2.91 to 4.58
- half_field_deg: 38.82 to 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.749 to 91.7 mm at f/2.91 to 4.58,
with a half field of 38.82 to 2.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7492 | 2.90658 | 38.8247 | 0.6 | 28.1807 | 4.5971 | 7.333 | 0.925943 |
| 2 | 30.0052 | 3.72119 | 6.8503 | 21.4792 | 4.9031 | 6.3517 | 14.7944 | 0.901492 |
| 3 | 91.6997 | 4.58238 | 2.2304 | 30.0457 | 2.1 | 21.1363 | 4.5758 | 0.895624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.95769 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 33.68335 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -358.2696 | 0.15 | air |  |
| 4 | 29.22272 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 71.95118 | d5 | air |  |
| 6 | 200.9995 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 7.36029 | 4 | air | asphere |
| 8 | -33.58337 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 13.29976 | 0.6939 | air |  |
| 10 | 13.65144 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | 162.1192 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.66982 | 2 | 1.497 / 81.6 | element 7 |
| 14 | 75.59153 | 2.6 | air |  |
| 15 | 13.37576 | 1.7 | 1.74993 / 45.4 | element 8, asphere |
| 16 | -11.69083 | 0.45 | 1.8061 / 33.3 | element 9 |
| 17 | 9.13583 | d17 | air |  |
| 18 | 16.30295 | 2.9 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -12.5023 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -38.77835 | d20 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.79768E-05 | -2.12141E-07 | -7.61782E-09 | 4.77942E-11 |
| 7 | 0 | 6.66509E-05 | -2.93266E-06 | 2.74874E-07 | -5.69183E-09 |
| 15 | 0 | -4.94612E-04 | -7.34009E-06 | -9.58053E-07 | 2.3696E-08 |
| 18 | 0 | -1.70925E-05 | 1.22307E-06 | -1.87306E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7492 | mm | 0.019 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.9261 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8247 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 30.0052 | mm | 0.12 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.90181 | mm | 0.015 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8503 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 91.6997 | mm | 0.367 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8969 | mm | 0.0458 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.2304 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
