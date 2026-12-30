# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.97

- lens: US5663836A/embodiment-13
- source: US5663836A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.97
- half_field_deg: 37.65 to 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 3 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.97, with a half field of 37.65 to 25.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.65 | 30.264 | 25.494161 |
| 2 | 44.3 | 5.91 | not given | 13.921 | 35.613054 |
| 3 | 70 | 7.97 | 25.5 | 3.614 | 51.567137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.82 | 1.8 | 1.83481 / 42.72 | element 1 |
| 2 | 17.227 | 5.81 | air | asphere |
| 3 | 24.972 | 3.8 | 1.80518 / 25.43 | element 2 |
| 4 | 49.739 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 11.413 | 6.35 | 1.51633 / 64.15 | element 3, asphere |
| 7 | -24.42 | 1.5 | 1.80518 / 25.43 | element 4 |
| 8 | 1760.52 | 6.06 | air |  |
| 9 | 23.054 | 3.29 | 1.59551 / 39.21 | element 5 |
| 10 | -23.127 | 2.18 | air |  |
| 11 | -10.739 | 1.8 | 1.804 / 46.57 | element 6, asphere |
| 12 | 185.993 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.0975 | -5.5651E-06 | 2.9336E-09 | -1.5492E-10 | 0 |
| 6 | 0 | -2.548E-05 | -1.2811E-07 | -1.1762E-09 | -6.9714E-12 |
| 11 | 0.0242 | -5.1143E-05 | -2.017E-07 | 4.4978E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Embodiment 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.5 | mm | 0.102 | printed | lens table of Embodiment 13 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.65 deg, position 1 | 6.08 | mm | 0.122 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.5859). The
  patent means something else, or the number was misread.
