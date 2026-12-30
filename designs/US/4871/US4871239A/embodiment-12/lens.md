# Zoom lens, 12 elements, 28.8 to 97.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-12
- source: US4871239A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 97.5
- f_number: 3.6 to 4.65
- half_field_deg: 36.87 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 97.5 mm at f/3.6 to 4.65, with a half field of 36.87 to 13.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.87 | 0.89 | 12.906 | 7.2 | 39.61763 |
| 2 | 50 | 4.1 | 23.365 | 11.899 | 6.685 | 5.4 | 51.24232 |
| 3 | 97.5 | 4.65 | 13.9 | 26.642 | 1 | 4.4 | 61.33015 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.855 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 58.753 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 40.586 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 112.184 | d5 | air |  |
| 6 | 98.794 | 1.3 | 1.807 / 39.71 | element 4, asphere |
| 7 | 14.276 | 6.35 | air |  |
| 8 | -55.998 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 38.465 | 0.467 | air |  |
| 10 | 25.625 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -36.953 | 1.94 | air |  |
| 12 | -21.855 | 1 | 1.713 / 53.93 | element 7 |
| 13 | -418.489 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 25.617 | 2.983 | 1.72 / 50.31 | element 8 |
| 16 | -91.302 | 0.221 | air |  |
| 17 | 21.621 | 4.7 | 1.56883 / 56.04 | element 9 |
| 18 | -23.202 | 0.2 | air |  |
| 19 | -21.501 | 1.97 | 1.80741 / 31.59 | element 10 |
| 20 | 23.665 | d20 | air |  |
| 21 | 38.681 | 6 | 1.61293 / 36.96 | element 11 |
| 22 | -17.716 | 1.646 | air |  |
| 23 | -18.951 | 1.287 | 1.84666 / 23.83 | element 12, asphere |
| 24 | -54.161 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.4115E-06 | 0 | 0 | 0 | 0 |
| 23 | 0 | -2.6702E-05 | -1.0675E-07 | -3.8834E-10 | 2.4813E-12 | -1.8198E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 97.5 | mm | 0.39 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
