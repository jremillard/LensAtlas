# Zoom lens, 9 elements, 6.9 to 38.8 mm, f/1.41 to 1.99

- lens: US5189558A/embodiment-10
- source: US5189558A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 38.8
- f_number: 1.41 to 1.99
- half_field_deg: 24.5 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 9 elements and 2 aspheric surfaces. The focal length is 6.9 to 38.8 mm at f/1.41 to
1.99, with a half field of 24.5 to 4.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 1.41 | 24.5 | 0.6 | 8.315 | 3.459 | 4.501 | 0.1314534 |
| 2 | 16.362 | not given | not given | 9.406 | 3.911 | 2.5 | 5.459 | 0.1326051 |
| 3 | 38.8 | 1.99 | 4.6 | 15.23 | 1 | 5.959 | 2 | 0.1313397 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.0767 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 19.556 | 4.2 | 1.60311 / 60.7 | element 2 |
| 3 | -600.3543 | 0.15 | air |  |
| 4 | 20.8028 | 3.3 | 1.65844 / 50.86 | element 3 |
| 5 | 127.7478 | d5 | air |  |
| 6 | 40.8164 | 0.8 | 1.6968 / 55.52 | element 4 |
| 7 | 6.1997 | 2.3 | air |  |
| 8 | -8.3248 | 0.7 | 1.60311 / 60.7 | element 5 |
| 9 | 8.9835 | 2 | 1.84666 / 23.78 | element 6 |
| 10 | 86.3663 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 8.2684 | 4.6 | 1.58913 / 60.97 | element 7, asphere |
| 13 | -15.6514 | 0.15 | air |  |
| 14 | 54.7313 | 5.0896 | 1.84666 / 23.78 | element 8 |
| 15 | 7.8285 | d15 | air |  |
| 16 | 7.0945 | 4 | 1.48749 / 70.2 | element 9, asphere |
| 17 | -11.6664 | d17 | air |  |
| 18 | infinity | 6 | 1.51633 / 64.15 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.0016E-04 | -1.7286E-06 | -3.7067E-08 |
| 16 | 0 | -6.9721E-04 | -3.3798E-06 | -3.7651E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.0276 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 16.362 | mm | 0.0654 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 38.8 | mm | 0.155 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 16 is printed -0.37651 x 10^-6. With it the light spot off the axis is about 1 mm
  wide; with 10^-7 it is about ten times smaller, on and off the axis. 10^-7 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
