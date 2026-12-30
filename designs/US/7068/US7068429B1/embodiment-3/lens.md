# Zoom lens, 10 elements, 6.35 to 17.95 mm, f/3.6 to 3.91

- lens: US7068429B1/embodiment-3
- source: US7068429B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.35 to 17.95
- f_number: 3.6 to 3.91
- half_field_deg: 31.6 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 10 elements and 6 aspheric
surfaces. The focal length is 6.35 to 17.95 mm at f/3.6 to 3.91, with a half field of 31.6 to 10.9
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.35 | 3.6 | 31.6 | 1 | 10.01 | 4.53 | 6.48 | -0.028615 |
| 2 | 17.95 | 3.91 | 10.9 | 8.55 | 2.45 | 2.37 | 8.63 | -0.029511 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.9285 | 0.82 | 1.92286 / 20.9 | element 1 |
| 2 | 15 | 2.2 | air |  |
| 3 | infinity | 10.3 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 15.0413 | 3.26 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -22.7747 | d6 | air | asphere |
| 7 | -22.7142 | 0.6 | 1.755 / 52.3 | element 3 |
| 8 | 7.5266 | 1.29 | air |  |
| 9 | -18.1072 | 0.61 | 1.51742 / 52.4 | element 4 |
| 10 | 6.9346 | 1.83 | 1.84666 / 23.8 | element 5 |
| 11 | 33.3034 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 6.4465 | 1.93 | 1.50842 / 56.4 | element 6, asphere |
| 14 | -30.4906 | 0.3 | air | asphere |
| 15 | 13.9329 | 0.6 | 1.84666 / 23.8 | element 7 |
| 16 | 8.5245 | d16 | air |  |
| 17 | 6.9674 | 0.65 | 1.92286 / 18.9 | element 8 |
| 18 | 5 | 2.79 | 1.48749 / 70.2 | element 9 |
| 19 | -20.8484 | 2.61 | air |  |
| 20 | -15.4088 | 1.1 | 1.56865 / 58.6 | element 10, asphere |
| 21 | -11944.28 | d21 | air | asphere |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.0295123 | 2.677629E-04 | -1.0690933E-04 | 6.204776E-06 | 6.6378182E-07 | -1.8924453E-08 | -2.2807156E-09 | -1.0642299E-09 | -1.3582263E-10 |
| 6 | 0.0007739 | 2.834135E-04 | -2.0219496E-05 | -1.3818341E-07 | 2.0669726E-06 | -5.3975569E-08 | 1.6890434E-08 | -2.8092697E-09 | 2.1808485E-10 |
| 13 | -0.4000683 | 0 | -2.0141608E-04 | 0 | 1.4908244E-06 | 0 | 5.5903571E-07 | 0 | -6.1280469E-09 |
| 14 | 0.0062477 | 0 | 2.093073E-04 | 0 | 6.3658202E-06 | 0 | 2.4545834E-07 | 0 | 1.0759209E-08 |
| 20 | 0.0686721 | 0 | -5.055847E-04 | 0 | -1.2829337E-05 | 0 | 2.4311622E-08 | 0 | 9.2006557E-09 |
| 21 | -0.4408171 | 0 | 2.6374215E-04 | 0 | -4.1889959E-06 | 0 | 6.9622172E-07 | 0 | -1.8357838E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 17.95 | mm | 0.0718 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
