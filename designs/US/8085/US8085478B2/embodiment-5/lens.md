# Zoom lens, 6 elements, 4.55 to 21.07 mm, f/2.88 to 7.78

- lens: US8085478B2/embodiment-5
- source: US8085478B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 21.07
- f_number: 2.88 to 7.78
- half_field_deg: 36.88 to 10.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 6 elements and 5 aspheric surfaces. The focal length is 4.55 to 21.07 mm
at f/2.88 to 7.78, with a half field of 36.88 to 10.42 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.55 | 2.88 | 36.88 | 13.64 | 4.91 | 3.6 |
| 2 | 13.23 | 5.46 | 16.32 | 2.46 | 14.48 | 3.58 |
| 3 | 21.07 | 7.78 | 10.42 | 0.29 | 23.08 | 3.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.347 | 1.05 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.285 | 1.61 | air | asphere |
| 3 | 9.383 | 1.9 | 2.2 / 17 | element 2 |
| 4 | 14.794 | d4 | air |  |
| 5 | 4.321 | 1.7 | 2 / 40 | element 3, asphere |
| 6 | 26.092 | 0.5 | 1.80809 / 22.8 | element 4 |
| 7 | 3.296 | 0.6 | air |  |
| 8 | 13.224 | 1.3 | 1.7725 / 49.6 | element 5, asphere |
| 9 | -22.061 | 0.5 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 17.492 | 1.42 | 1.6968 / 55.5 | element 6 |
| 12 | -66.105 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -552.558 | 1.17613E-04 | 1.69941E-06 | -6.1842E-08 | 4.01512E-10 | 0 |
| 2 | -1.68185 | 1.17631E-03 | -1.82191E-05 | 9.43969E-07 | -1.81545E-08 | 0 |
| 5 | -1.08494 | 1.06827E-03 | 1.19765E-05 | 7.99367E-07 | -3.06143E-09 | 1E-08 |
| 8 | 12.3124 | 4.58023E-09 | 4.58023E-11 | 4.58023E-13 | 4.58023E-15 | 0 |
| 9 | 15.6985 | 5.15497E-04 | -4.33305E-05 | 6.72224E-13 | 6.72224E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.88 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 13.23 | mm | 0.0529 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.58 | mm | 0.0143 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.32 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.07 | mm | 0.0843 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.56 | mm | 0.0142 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.42 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.99365): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 3.5479): printed BF 3.58 against paraxial focus 3.548 of the
  printed (rounded) table.
- **Doubtful value** `bf_3` (calculated 3.48058): printed BF 3.56 against paraxial focus 3.481 of
  the printed (rounded) table.
