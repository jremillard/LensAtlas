# Zoom lens, 6 elements, 39.33 to 101.33 mm, f/4.66 to 9.21

- lens: US5808812A/embodiment-5
- source: US5808812A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 4.66 to 9.21
- half_field_deg: 28.18 to 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 39.33 to 101.33 mm at f/4.66 to 9.21, with a half field of
28.18 to 8 degrees. The table gives 3 positions.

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
| 1 | 39.33 | 4.66 | 28.18 | 16.94933 | 7.020862 |
| 2 | 63.13 | 6.63 | 18.4 | 8.17692 | 28.123042 |
| 3 | 101.33 | 9.21 | 8 | 2.7119 | 61.992799 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.6092 | 1.5 | 1.717 / 47.94 | element 1 |
| 2 | 83.7186 | 0.4281 | air |  |
| 3 | 47.3604 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 37.8779 | 5.4639 | air | asphere |
| 5 | 36.5431 | 2.3818 | 1.78472 / 25.68 | element 3 |
| 6 | 18.6773 | 7.6635 | 1.5725 / 57.76 | element 4 |
| 7 | -20.3218 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -238.1067 | 3.6 | 1.60342 / 38.02 | element 5, asphere |
| 10 | -37.3898 | 4.7899 | air |  |
| 11 | -11.5102 | 1.6 | 1.64 / 60.09 | element 6 |
| 12 | -180.3267 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.1622 | -1.409E-04 | 2.0682E-08 | 1.5115E-09 | -1.831E-12 |
| 4 | 0 | -1.0563E-04 | 4.4081E-07 | 0 | 0 |
| 9 | 0 | 3.8031E-05 | 2.5861E-07 | 4.2503E-10 | 4.2809E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.02 | mm | 0.0281 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.02 | mm | 0.0316 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.02 | mm | 0.0507 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 28.123),
  `bf_3` (calculated 61.9928). The patent means something else, or the number was misread.
