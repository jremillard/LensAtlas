# Zoom lens, 5 elements, 28 to 70 mm, f/4.6 to 7.56

- lens: US5663836A/embodiment-8
- source: US5663836A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.56
- half_field_deg: 37.65 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 5 elements and 3 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.56, with a half field of 37.65 to 17.15 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.65 | 34.954 | 34.988933 |
| 2 | 44.3 | 5.75 | 25.995 | 15.359 | 46.263914 |
| 3 | 70 | 7.56 | 17.15 | 3.001 | 64.040942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.907 | 1.8 | 1.8044 / 39.58 | element 1 |
| 2 | 15.748 | 5 | air | asphere |
| 3 | 24.053 | 4.2 | 1.78472 / 25.68 | element 2 |
| 4 | 61.355 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 13.459 | 5.92 | 1.58913 / 61.18 | element 3, asphere |
| 7 | -15.04 | 1.5 | 1.6668 / 33.04 | element 4 |
| 8 | -204.731 | 6.65 | air |  |
| 9 | -38.795 | 1.8 | 1.6779 / 55.33 | element 5, asphere |
| 10 | 182.517 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3663 | -1.1938E-06 | 6.511E-09 | -8.638E-11 | 0 |
| 6 | -0.0767 | 4.1782E-06 | 1.6006E-07 | -2.3806E-09 | 3.6353E-11 |
| 9 | 18.6285 | -8.7703E-05 | -5.0475E-07 | -9.9444E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.65 deg, position 1 | 5.681 | mm | 0.114 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.3 | mm | 0.185 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64 | mm | 0.256 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.5687). The
  patent means something else, or the number was misread.
