# Zoom lens, 11 elements, 29 to 87 mm, f/3.5 to 5.9

- lens: US6757108B2/embodiment-7
- source: US6757108B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87
- f_number: 3.5 to 5.9
- half_field_deg: 38.1 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 29 to 87 mm at f/3.5 to 5.9, with a half field of 38.1 to 13.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38.1 | 34.82 | 5.07 | 7.91 | 36.68579 |
| 2 | 52.85 | 4.5 | 22 | 11.65 | 8.08 | 5.32 | 52.7389 |
| 3 | 87 | 5.9 | 13.7 | 1.35 | 11.7 | 1.34 | 73.307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.862 | 1.2 | 1.60311 / 60.7 | element 1 |
| 2 | 20.959 | 8.91 | air |  |
| 3 | 218.908 | 1.5 | 1.6779 / 55.3 | element 2 |
| 4 | 36.179 | 1.18 | air |  |
| 5 | 34.154 | 3.5 | 1.84666 / 23.8 | element 3 |
| 6 | 69.896 | 0.2 | air |  |
| 7 | 61.265 | 1.5 | 1.58547 / 29.9 | element 4, asphere |
| 8 | 46.22 | d8 | air |  |
| 9 | 25.294 | 4.44 | 1.58913 / 61.2 | element 5 |
| 10 | -54.811 | 0.1 | air |  |
| 11 | 30.668 | 4.64 | 1.51742 / 52.4 | element 6 |
| 12 | -28.088 | 1 | 1.80518 / 25.4 | element 7 |
| 13 | 175.833 | d13 | air |  |
| 14 | -67.968 | 4.05 | 1.80518 / 25.4 | element 8 |
| 15 | -14 | 1 | 1.8061 / 40.9 | element 9 |
| 16 | 42.304 | d16 | air |  |
| 17 | -743.698 | 3.37 | 1.7725 / 49.6 | element 10 |
| 18 | -20.01 | 1.14 | air |  |
| 19 | -14.826 | 1 | 1.80518 / 25.4 | element 11 |
| 20 | -23.413 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 3.0142E-06 | -7.2479E-11 | 8.7347E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 52.85 | mm | 0.211 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.7 | mm | 0.147 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.79 | mm | 0.211 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.77 | mm | 0.295 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 73.307). The
  patent prints spaces for this position that do not give them.
