# Zoom lens, 8 elements, 39.28 to 200 mm, f/5.8 to 14.1

- lens: US6657792B2/embodiment-1
- source: US6657792B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.28 to 200
- f_number: 5.8 to 14.1
- half_field_deg: 28 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39.28 to 200 mm at f/5.8 to 14.1, with a half field of 28 to
6.1 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 39.28 | 5.8 | 28 | 2.5 | 4 | 13.88 | 9.362782 |
| 2 | 90 | 11.4 | 13.5 | 11.63 | 4 | 4.75 | 39.76376 |
| 3 | 90 | 9.4 | 13 | 11.72 | 0.5 | 8.16 | 31.37986 |
| 4 | 200 | 14.1 | 6.1 | 17.59 | 0.5 | 2.3 | 86.5428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.99 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -40.187 | 0.1 | air |  |
| 3 | 29.998 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -55.568 | d4 | air |  |
| 5 | -31.413 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 11.786 | 2.78 | 1.84666 / 23.8 | element 4 |
| 7 | 74.437 | d7 | air |  |
| 8 | 13.198 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | 8.777 | 5.59 | 1.58636 / 60.9 | element 6 |
| 10 | -25.902 | d10 | air | asphere |
| 11 | 33.087 | 2.9 | 1.58547 / 29.9 | element 7, asphere |
| 12 | 286.686 | 5.29 | air | asphere |
| 13 | -9.899 | 1.5 | 1.72916 / 54.7 | element 8 |
| 14 | -1005.374 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.5922E-05 | -2.0286E-07 | 0 |
| 11 | 0 | 2.027E-05 | -1.9872E-07 | 9.7064E-09 |
| 12 | 0 | -7.9376E-05 | 1.2147E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.28 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 200 | mm | 0.8 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.37 | mm | 0.0375 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.83 | mm | 0.159 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.45 | mm | 0.126 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 86.95 | mm | 0.348 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_4` (calculated 86.5428). The
  patent prints spaces for this position that do not give them.
- Zoom positions 2 and 3 have the same focal length. There the distance between the second and third
  lens group changes from the longer to the shorter value.
