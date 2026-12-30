# Zoom lens, 10 elements, 39 to 216.01 mm, f/5.8 to 13.8

- lens: US6833963B2/embodiment-3
- source: US6833963B2
- example: Table 3, Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 216.01
- f_number: 5.8 to 13.8
- half_field_deg: 28.2 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 39 to 216.01 mm at f/5.8 to 13.8, with a half field of 28.2
to 5.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 11, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5.8 | 28.2 | 2.5 | 4.73 | 13.27 | 9.327271 |
| 2 | 50 | 7.2 | 22.8 | 4.34 | 4.73 | 10.44 | 16.96135 |
| 3 | 120 | 11.5 | 10 | 14.63 | 0.5 | 5.55 | 50.34238 |
| 4 | 216.01 | 13.8 | 5.7 | 17.46 | 0.5 | 2.72 | 102.943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.647 | 1 | 1.72752 / 36.3 | element 1 |
| 2 | 100 | 2.65 | 1.8467 / 44.4 | element 2 |
| 3 | -45.428 | 0.1 | air |  |
| 4 | 59.163 | 3 | 1.497 / 81.6 | element 3 |
| 5 | -49.2 | d5 | air |  |
| 6 | -30.843 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 16.085 | 4.8 | 1.85266 / 24.7 | element 5 |
| 8 | 92.858 | d8 | air |  |
| 9 | 13.505 | 1.4 | 1.84666 / 23.8 | element 6 |
| 10 | 9.3 | 6.23 | 1.58636 / 60.9 | element 7 |
| 11 | -30.25 | d11 | air | asphere |
| 12 | -114.325 | 2.8 | 1.58547 / 29.9 | element 8, asphere |
| 13 | -29.665 | 4.25 | air |  |
| 14 | -9.924 | 1 | 1.74422 / 52.1 | element 9 |
| 15 | 200 | 2.14 | 1.84666 / 23.8 | element 10 |
| 16 | -202.928 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 6.7049E-05 | 7.0405E-09 | 0 |
| 12 | 0 | 7.81E-05 | 1.7716E-07 | 2.4679E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Table 3, Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 3, Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | Table 3, Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 216.01 | mm | 0.864 | printed | Table 3, Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths and image distances are 0.2 to 0.5 % smaller than printed (9.36, 16.99, 50.48
  and 103.45 are printed for the image distance). The focal lengths of the first and the fourth
  group are 76.98 and -19.49 instead of 77.07 and -19.47. No single misprint explains this.
- The table was read by an AI from the text of the patent and traced before it was taken.
