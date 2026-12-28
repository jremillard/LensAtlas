# Zoom lens, 13 elements, 5.975 to 23.897 mm, f/1.45 to 2.38

- lens: US9274324B2/embodiment-3
- source: US9274324B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.975 to 23.897
- f_number: 1.45 to 2.38
- half_field_deg: 37.14 to 10.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 13 elements and 6 aspheric surfaces. The focal length is
5.975 to 23.897 mm at f/1.45 to 2.38, with a half field of 37.14 to 10.24 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d2 | d8 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9746 | 1.44511 | 37.1393 | 0.5 | 18.7352 | 4.268 | 1 |
| 2 | 11.9355 | 1.73607 | 20.9384 | 5.66 | 7.2189 | 7.5375 | 2.2743 |
| 3 | 23.8973 | 2.38255 | 10.2399 | 8.644 | 0.15 | 17.8758 | 2.1005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.244 | 4.464 | 1.62336 / 61.9 | element 1 |
| 2 | 62.81 | d2 | air |  |
| 3 | 51.583 | 0.75 | 1.73173 / 53.1 | element 2, asphere |
| 4 | 8.318 | 5.615 | air | asphere |
| 5 | -21.05 | 1 | 1.64101 / 60.2 | element 3 |
| 6 | 21.164 | 0.15 | air |  |
| 7 | 18.331 | 1.981 | 1.99 / 19 | element 4 |
| 8 | 54.051 | d8 | air |  |
| 9 | 14.11 | 1.985 | 1.90637 / 32 | element 5, asphere |
| 10 | -2150.469 | 1.464 | air |  |
| 11 | 12.361 | 1.94 | 1.71972 / 54.3 | element 6 |
| 12 | -689.693 | 0.5 | 1.93464 / 19.9 | element 7 |
| 13 | 9.89 | 1.873 | air |  |
| 14 | infinity | 0.946 | air | stop |
| 15 | 163.72 | 1 | 1.93168 / 25.6 | element 8 |
| 16 | 18.119 | 0.854 | air |  |
| 17 | 13.536 | 2.604 | 1.70623 / 55.2 | element 9, asphere |
| 18 | -19.555 | d18 | air | asphere |
| 19 | 19.754 | 1.583 | 1.99 / 19 | element 10 |
| 20 | 62.396 | d20 | air |  |
| 21 | 24.717 | 0.75 | 1.66426 / 30.9 | element 11, asphere |
| 22 | 11.198 | 0.15 | air |  |
| 23 | 9.247 | 1.618 | 1.8761 / 41.2 | element 12 |
| 24 | 15.444 | 0.5 | 1.71256 / 36.7 | element 13 |
| 25 | 10.554 | 3.53184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.70896E-05 | 5.7044E-07 | -3.32025E-09 | 6.47842E-12 |
| 4 | 0 | -5.37307E-05 | -3.50264E-07 | 4.30784E-09 | 7.70405E-11 |
| 9 | 0.568103 | -7.51511E-05 | -5.41161E-07 | 3.34753E-09 | -6.19723E-11 |
| 17 | 0 | -1.72215E-04 | 1.53568E-07 | 9.4905E-09 | 0 |
| 18 | 0 | -6.2094E-05 | -5.72056E-08 | 8.02586E-10 | 2.36175E-10 |
| 21 | 0 | -6.11523E-05 | -4.2047E-07 | 2.31432E-08 | -4.21001E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9746 | mm | 0.0239 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.53184 | mm | 0.0141 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.1393 deg, position 1 | 3.85 | mm | 0.077 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 11.9355 | mm | 0.0477 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.53184 | mm | 0.0141 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9384 deg, position 2 | 4.27 | mm | 0.0854 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 23.8973 | mm | 0.0956 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.53184 | mm | 0.0141 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.2399 deg, position 3 | 4.27 | mm | 0.0854 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image.
- **Doubtful value** `bf_2` (calculated 3.55308): one design BF 3.53184 is printed for all
  positions; paraxial focus at position 2 is 3.5531.
- **Doubtful value** `bf_3` (calculated 3.51729): one design BF for all positions; paraxial focus at
  position 3 is 3.5173.
