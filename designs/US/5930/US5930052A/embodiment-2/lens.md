# Zoom lens, 6 elements, 39.33 to 101.5 mm, f/4.5 to 11

- lens: US5930052A/embodiment-2
- source: US5930052A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.5
- f_number: 4.5 to 11
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 6
elements and 2 aspheric surfaces. The focal length is 39.33 to 101.5 mm at f/4.5 to 11, with a half
field of 28.3 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.5 | 28.3 | 11.24 | 12.394345 |
| 2 | 70 | 7.8 | 17.1 | 4.56 | 40.300827 |
| 3 | 101.5 | 11 | 12 | 1.9 | 68.98802 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.071 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | -27.681 | 0.5 | air |  |
| 3 | 25.924 | 1.8 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 29.819 | 3.87 | air |  |
| 5 | 62.795 | 4 | 1.51255 / 67.6 | element 3 |
| 6 | -9.244 | 1.6 | 1.825 / 34.5 | element 4 |
| 7 | -12.731 | 1.6 | air |  |
| 8 | infinity | d8 | air | stop in the patent, stop |
| 9 | -58.173 | 3.03 | 1.58547 / 29.9 | 8 in the patent, element 5, asphere |
| 10 | -22.582 | 3.85 | air | 9 in the patent |
| 11 | -10.047 | 1.4 | 1.77256 / 47.9 | 10 in the patent, element 6 |
| 12 | -53.891 | d12 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.1049E-05 | -5.3382E-07 | 0 |
| 9 | 0 | 6.6587E-05 | 3.8342E-07 | 3.2138E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.38 | mm | 0.0415 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.27 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.92 | mm | 0.268 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 12.3943),
  `bf_2` (calculated 40.3008), `bf_3` (calculated 68.988). The patent means something else, or the
  number was misread.
