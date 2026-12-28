# Zoom lens, 12 elements, 4.82 to 120.36 mm, f/1.65 to 4

- lens: US9804369B2/embodiment-1
- source: US9804369B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.82 to 120.36
- f_number: 1.65 to 4
- half_field_deg: 33.97 to 1.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.82 to 120.36 mm at f/1.65
to 4, with a half field of 33.97 to 1.55 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.82 | 1.65 | 33.97 | 0.6 | 27.32 | 11.23 | 7.79 |
| 2 | 41.91 | 3.58 | 4.43 | 21.88 | 6.04 | 3.8 | 15.22 |
| 3 | 120.36 | 4 | 1.55 | 26.55 | 1.37 | 16.97 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 32.797 | 5.73 | 1.497 / 81.5 | element 2 |
| 3 | 279.125 | 0.15 | air |  |
| 4 | 34.086 | 3.95 | 1.497 / 81.5 | element 3 |
| 5 | 134.865 | 0.1 | air |  |
| 6 | 30.111 | 2.67 | 1.6968 / 55.5 | element 4 |
| 7 | 63.538 | d7 | air |  |
| 8 | 54.884 | 0.5 | 1.95375 / 32.3 | element 5 |
| 9 | 6.097 | 2.16 | air |  |
| 10 | 30.843 | 0.45 | 1.83481 / 42.7 | element 6 |
| 11 | 16.287 | 1.52 | air |  |
| 12 | -16.393 | 0.45 | 1.83481 / 42.7 | element 7 |
| 13 | 33.793 | 0.15 | air |  |
| 14 | 16.874 | 1.72 | 1.95906 / 17.5 | element 8 |
| 15 | -48.857 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 10.691 | 4.72 | 1.58313 / 59.5 | element 9, asphere |
| 18 | -24.394 | 1.46 | air | asphere |
| 19 | 21.604 | 0.5 | 2.00069 / 25.5 | element 10 |
| 20 | 10.45 | d20 | air |  |
| 21 | 18.509 | 3.9 | 1.60311 / 60.6 | element 11 |
| 22 | -10.164 | 0.5 | 2.00069 / 25.5 | element 12 |
| 23 | -17.092 | d23 | air |  |
| 24 | infinity | 1.5 | 1.515 / 70 |  |
| 25 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 |
|---|---|---|---|---|
| 17 | -1.02686 | -1.84598E-05 | 2.58119E-06 | 1.1754E-08 |
| 18 | -12.1069 | -3.21956E-05 | 4.618E-06 | -1.59425E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.58 | mm | 0.0503 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.97 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 41.91 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.01 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.43 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 120.36 | mm | 0.481 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0602 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.55 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.09331): the printed height is that without distortion.
