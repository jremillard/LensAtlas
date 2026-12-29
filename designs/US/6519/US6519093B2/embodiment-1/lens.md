# Zoom lens, 8 elements, 39 to 136 mm, f/5.3 to 12.9

- lens: US6519093B2/embodiment-1
- source: US6519093B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 136
- f_number: 5.3 to 12.9
- half_field_deg: 28.3 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 39 to 136 mm at f/5.3 to 12.9, with a half field of 28.3 to 9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.3 | 28.3 | 3.3 | 11.28 | 11.75499 |
| 2 | 70 | 7 | 16.9 | 1.8 | 4.6 | 43.86546 |
| 3 | 136 | 12.9 | 9 | 0.25 | 2.09 | 87.85309 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.283 | 1.8 | 1.5 / 67.9 | element 1 |
| 2 | 25.9 | 1.64 | air |  |
| 3 | -22.836 | 1.4 | 1.7433 / 49.3 | element 2 |
| 4 | 88.74 | 1.9 | 1.67912 / 30.7 | element 3 |
| 5 | -88.74 | d5 | air |  |
| 6 | 17.123 | 5.3 | 1.48749 / 70.2 | element 4 |
| 7 | -15.549 | 1.6 | 1.81506 / 27.9 | element 5 |
| 8 | -39.222 | 1.33 | air |  |
| 9 | 125.886 | 3 | 1.73077 / 40.5 | element 6 |
| 10 | -31.796 | 1 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -43.251 | 2.8 | 1.58547 / 29.9 | element 7, asphere |
| 13 | -20.3 | 4.11 | air |  |
| 14 | -10.658 | 1.8 | 1.775 / 49.3 | element 8 |
| 15 | -77.246 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.449E-05 | 1.13E-07 | -3.563E-11 |
| 12 | 0 | 4.819E-05 | 1.967E-07 | 2.049E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the table of coefficients gives the second one to surface 11, which is the plane of the
  stop. In the lens table surface 12 carries the asterisk, so the coefficients stand there.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 78.2632). The
  two printed spaces of this position do not give the printed focal length.
