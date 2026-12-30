# Zoom lens, 10 elements, 6.26 to 17.69 mm, f/3.6 to 3.84

- lens: US7068429B1/embodiment-7
- source: US7068429B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.26 to 17.69
- f_number: 3.6 to 3.84
- half_field_deg: 31.5 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 10 elements and 4 aspheric
surfaces. The focal length is 6.26 to 17.69 mm at f/3.6 to 3.84, with a half field of 31.5 to 11.2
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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.26 | 3.6 | 31.5 | 1 | 10.13 | 5.92 | 1 | 0.028431 |
| 2 | 17.69 | 3.84 | 11.2 | 9.07 | 2.07 | 2.5 | 4.41 | 0.028545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.7183 | 0.85 | 1.92286 / 20.9 | element 1 |
| 2 | 15.2505 | 2.5 | air |  |
| 3 | infinity | 11 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 25.163 | 3.01 | 1.804 / 46.6 | element 2 |
| 6 | -40.3452 | 0.1 | air |  |
| 7 | 19.6031 | 2.11 | 1.72916 / 54.7 | element 3 |
| 8 | 38.1494 | d8 | air |  |
| 9 | -30.4862 | 0.6 | 1.6393 / 44.9 | element 4 |
| 10 | 6.2305 | 1.43 | air |  |
| 11 | -18.0172 | 0.61 | 1.51742 / 52.4 | element 5 |
| 12 | 6.2876 | 1.84 | 1.84666 / 23.8 | element 6 |
| 13 | 25.143 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 8.3102 | 1.63 | 1.56865 / 58.6 | element 7, asphere |
| 16 | -168.3031 | d16 | air | asphere |
| 17 | 8.7299 | 1.06 | 1.92286 / 18.9 | element 8 |
| 18 | 5 | 2.7 | 1.48749 / 70.2 | element 9 |
| 19 | -58.7601 | d19 | air |  |
| 20 | -247.8095 | 1.26 | 1.50842 / 56.4 | element 10, asphere |
| 21 | -40.2664 | 8.15 | air | asphere |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.2750196 | -9.9714357E-06 | 2.6765148E-06 | 5.9938045E-07 | -5.4641067E-09 |
| 16 | 0.0006706 | 2.1814041E-04 | 5.9999762E-06 | 2.5575942E-07 | 1.126603E-08 |
| 20 | 0.0673228 | -2.1556947E-04 | -8.0877758E-06 | -1.5269604E-07 | 8.827159E-09 |
| 21 | -0.4473359 | 9.3219866E-05 | -1.5259534E-05 | 4.0228307E-07 | -2.0208746E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.26 | mm | 0.025 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 17.69 | mm | 0.0708 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
