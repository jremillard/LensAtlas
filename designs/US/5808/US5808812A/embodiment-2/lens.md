# Zoom lens, 6 elements, 39.33 to 101.34 mm, f/4.66 to 9.21

- lens: US5808812A/embodiment-2
- source: US5808812A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.34
- f_number: 4.66 to 9.21
- half_field_deg: 28.22 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 39.33 to 101.34 mm at f/4.66 to 9.21, with a half field of
28.22 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.66 | 28.22 | 16.7794 | 6.782024 |
| 2 | 63.13 | 6.63 | 18.6 | 8.11182 | 28.7004 |
| 3 | 101.34 | 9.21 | 5 | 2.7119 | 63.883161 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.5028 | 1.5 | 1.717 / 47.94 | element 1 |
| 2 | 61.1744 | 2.3676 | air |  |
| 3 | 28.8644 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 31.9817 | 5.498 | air | asphere |
| 5 | 58.7607 | 2.7639 | 1.78472 / 25.68 | element 3 |
| 6 | 23.9349 | 7.863 | 1.61405 / 54.95 | element 4 |
| 7 | -20.4334 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -54.4405 | 3.6 | 1.54814 / 45.78 | element 5, asphere |
| 10 | -28.2114 | 4.9106 | air |  |
| 11 | -11.1727 | 1.6 | 1.64 / 60.09 | element 6 |
| 12 | -57.3074 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.1667 | -8.9113E-05 | -4.2061E-07 | 1.794E-09 | -8.7827E-12 |
| 4 | 0 | -5.2036E-05 | -5.5691E-08 | 0 | 0 |
| 9 | 0 | 4.8932E-05 | -2.5441E-08 | 7.0566E-09 | -3.0351E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.78 | mm | 0.0271 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.78 | mm | 0.0316 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.34 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.78 | mm | 0.0507 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 28.7004),
  `bf_3` (calculated 63.8832). The patent means something else, or the number was misread.
