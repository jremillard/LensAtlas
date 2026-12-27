# Zoom lens, 10 elements, 1.54 to 12.3 mm, f/1.6 to 4.5

- lens: US9715092B2/embodiment-4
- source: US9715092B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.54 to 12.3
- f_number: 1.6 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1.54 to 12.3 mm
at f/1.6 to 4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.54 | 1.6 | not given | 39.01 | 1.5 | 2.3 |
| 2 | 2.55 | 1.83 | not given | 21.44 | 3.2 | 3.38 |
| 3 | 12.3 | 4.5 | not given | 1.5 | 10.12 | 22.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.178 | 1.6 | 1.788 / 47.4 | element 1 |
| 2 | 14.433 | 7.41 | air |  |
| 3 | 37.22 | 1 | 1.788 / 47.4 | element 2 |
| 4 | 8.622 | 11.38 | air |  |
| 5 | -21.875 | 0.55 | 1.755 / 52.3 | element 3 |
| 6 | 21.735 | 0.18 | air |  |
| 7 | 19.64 | 1.9 | 1.95906 / 17.5 | element 4 |
| 8 | 163.886 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.916 | 6 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -422.86 | 2.22 | air | asphere |
| 12 | 24.068 | 0.4 | 1.84666 / 23.8 | element 6 |
| 13 | 8.682 | 3.45 | 1.497 / 81.5 | element 7 |
| 14 | -16.004 | 0.15 | air |  |
| 15 | 374.184 | 1.04 | 1.497 / 81.5 | element 8 |
| 16 | -78.545 | d16 | air |  |
| 17 | -90.808 | 0.7 | 1.7725 / 49.6 | element 9 |
| 18 | 30.576 | d18 | air |  |
| 19 | 16.079 | 2.08 | 1.497 / 81.5 | element 10 |
| 20 | -33.506 | 2 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.00732309 | -2.52328E-05 | 2.49313E-07 | -3.36977E-10 | -5.62066E-12 |
| 11 | 0 | 1.64347E-04 | 6.47698E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.54 | mm | 0.00616 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 2.55 | mm | 0.0102 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.82 | mm | 0.0193 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 12.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0193 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 4.7813). The patent means something else, or the number was misread.
