# Zoom lens, 11 elements, 6.49 to 48.9 mm, f/1.6 to 2.2

- lens: US5189558A/embodiment-5
- source: US5189558A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 48.9
- f_number: 1.6 to 2.2
- half_field_deg: 25.9 to 3.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 11 elements and 1 aspheric surface. The focal length is 6.49 to 48.9 mm at f/1.6 to
2.2, with a half field of 25.9 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by P = 1 + K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 1.6 | 25.9 | 1.3 | 16.536 | 5.837 | 3.467 | 0.008775733 |
| 2 | 17.82 | not given | not given | 10.352 | 7.483 | 3.797 | 5.507 | 0.00815302 |
| 3 | 48.9 | 2.2 | 3.7 | 16.336 | 1.5 | 7.805 | 1.5 | 0.005244509 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.6591 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 25.6867 | 5.2 | 1.60311 / 60.7 | element 2 |
| 3 | -88.1045 | 0.15 | air |  |
| 4 | 19.1934 | 3.75 | 1.60311 / 60.7 | element 3 |
| 5 | 58.7953 | d5 | air |  |
| 6 | -157.6505 | 1.1026 | 1.6968 / 55.52 | element 4 |
| 7 | 7.6914 | 2 | air |  |
| 8 | -13.725 | 1 | 1.6968 / 55.52 | element 5 |
| 9 | 8.3911 | 2.4 | 1.80518 / 25.43 | element 6 |
| 10 | 204.958 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 11.4645 | 4.2 | 1.6968 / 55.52 | element 7 |
| 13 | -41.1109 | 0.3 | air |  |
| 14 | 9.3876 | 2.4 | 1.6968 / 55.52 | element 8 |
| 15 | 28.3293 | 0.4948 | air |  |
| 16 | -24.6734 | 1.2104 | 1.80518 / 25.43 | element 9 |
| 17 | 8.4053 | d17 | air |  |
| 18 | 24.2967 | 2 | 1.60311 / 60.7 | element 10 |
| 19 | -36.3424 | 0.1 | air |  |
| 20 | 10.7865 | 2 | 1.60311 / 60.7 | element 11, asphere |
| 21 | 70 | d21 | air |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 | filter or cover plate |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 | filter or cover plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -1.7524E-04 | -7.0866E-06 | 2.3328E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 17.82 | mm | 0.0713 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 20 is printed 0.23328 x 10^6 without a minus sign in the power. It is read as 10^-6;
  the trace is sharpest with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
