# Zoom lens, 12 elements, 6.33 to 17.89 mm, f/3.61 to 3.82

- lens: US7068429B1/embodiment-12
- source: US7068429B1
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.33 to 17.89
- f_number: 3.61 to 3.82
- half_field_deg: 31.2 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 12 elements and 4 aspheric
surfaces. The focal length is 6.33 to 17.89 mm at f/3.61 to 3.82, with a half field of 31.2 to 11
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.33 | 3.61 | 31.2 | 1 | 9.51 | 5.12 | 1.8 | 0.014607 |
| 2 | 17.89 | 3.82 | 11 | 8.45 | 2.07 | 2.37 | 4.55 | 0.000088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.544 | 0.85 | 1.92286 / 20.9 | element 1 |
| 2 | 16.0813 | 2.39 | air |  |
| 3 | infinity | 11 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 2.5 | 1.72916 / 54.7 | element 2 |
| 6 | -29.9463 | 0.1 | air |  |
| 7 | 15.5242 | 2.6 | 1.6516 / 58.5 | element 3 |
| 8 | -146.4572 | d8 | air |  |
| 9 | -27.8128 | 0.65 | 1.804 / 46.6 | element 4 |
| 10 | 6.8198 | 1.22 | air |  |
| 11 | -18.0172 | 0.61 | 1.51742 / 52.4 | element 5 |
| 12 | 6.5415 | 1.78 | 1.84666 / 23.8 | element 6 |
| 13 | 34.7274 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 5.7286 | 2.02 | 1.50842 / 56.4 | element 7, asphere |
| 16 | -28.4053 | 0.3 | air | asphere |
| 17 | 6.7366 | 0.6 | 1.84666 / 23.8 | element 8 |
| 18 | 5.0413 | d18 | air |  |
| 19 | 7.7654 | 0.6 | 1.92286 / 18.9 | element 9 |
| 20 | 4.9912 | 2.68 | 1.48749 / 70.2 | element 10 |
| 21 | -53.1342 | d21 | air |  |
| 22 | 329.681 | 1.35 | 1.48749 / 70.2 | element 11 |
| 23 | -27.6498 | 1.5 | air |  |
| 24 | -7.0002 | 0.8 | 1.56865 / 58.6 | element 12, asphere |
| 25 | -11.8557 | 3.92 | air | asphere |
| 26 | infinity | 1 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.3802766 | -2.7553991E-04 | 3.3240069E-06 | 5.5701538E-07 | -5.0446837E-09 |
| 16 | -0.0001231 | 2.4724718E-04 | 9.0326726E-06 | 3.0573193E-07 | 1.0336901E-08 |
| 24 | 0.2181633 | -1.0160244E-04 | -5.6011557E-06 | 5.2695311E-08 | 9.2709251E-09 |
| 25 | -0.411653 | -9.1744522E-05 | -2.0826097E-05 | 3.0080938E-07 | -2.3342253E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.33 | mm | 0.0253 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 17.89 | mm | 0.0716 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
