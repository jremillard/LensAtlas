# Zoom lens, 3 elements, 29.731 to 54.32 mm, f/5.65 to 10.33

- lens: US5995298A/embodiment-3
- source: US5995298A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.731 to 54.32
- f_number: 5.65 to 10.33
- half_field_deg: 36.05 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 3 elements and one
aspheric surface. The focal length is 29.731 to 54.32 mm at f/5.65 to 10.33, with a half field of
36.05 to 21.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.9 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 29.731 | 5.65 | 36.05 | 15.574 | 9.497457 |
| 2 | 39.32 | 7.48 | 28.8 | 11.499 | 20.889299 |
| 3 | 54.32 | 10.33 | 21.7 | 8.01 | 38.709653 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.305 | 2.03 | 1.58364 / 30.3 | element 1, asphere |
| 2 | 186.209 | 1 | air |  |
| 3 | 48.986 | 3.15 | 1.49023 / 57.6 | element 2 |
| 4 | -7.414 | d4 | air |  |
| 5 | -12.436 | 2.38 | 1.49023 / 57.6 | element 3 |
| 6 | 299.178 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 13.95612 | -2.0596E-04 | 1.3181E-09 | -5.4438E-15 | -1.2416E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.731 | mm | 0.119 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 39.32 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 54.32 | mm | 0.217 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.497 | mm | 0.05 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.889 | mm | 0.0836 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.71 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Table 11 prints the last space d4 as 3.010, Table 9 as 8.010. Only 8.010 gives the printed focal
  length.
