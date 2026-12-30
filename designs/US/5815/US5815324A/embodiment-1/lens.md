# Zoom lens, embodiment 1

- lens: US5815324A/embodiment-1
- source: US5815324A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 68.6
- f_number: 4.98 to 9.57
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 5 elements and 2 aspheric surfaces. The focal length is 35.7 to 68.6 mm at f/4.98 to 9.57. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 35.7 | 4.98 | 8.851 | 11.002 |
| 2 | 46 | 6.42 | 5.676 | 21.01987 |
| 3 | 68.6 | 9.57 | 2.05 | 43.00328 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.648 | 1.25 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 21.358 | 0.711 | air |  |
| 3 | 95.401 | 1.6 | 1.84666 / 23.83 | element 2 |
| 4 | 33.289 | 3.7 | air |  |
| 5 | 58.559 | 2.017 | 1.5168 / 64.2 | element 3 |
| 6 | -10.46 | 2.05 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -22.375 | 2 | 1.5834 / 30.23 | element 4, asphere |
| 9 | -20.727 | 4.881 | air |  |
| 10 | -7.681 | 1 | 1.65844 / 50.85 | element 5 |
| 11 | -17.944 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.1745E-04 | -1.6445E-06 | -5.0958E-08 | -5.7513E-10 | 1.0815E-10 |
| 8 | 0 | 1.8231E-04 | -3.8461E-06 | 2.6085E-07 | -5.3713E-09 | 4.5517E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.143 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 58.259 for r5. With 58.559 all three printed focal lengths follow within 0.01
  percent; with 58.259 they are 0.3 to 0.45 percent too short.
- The table prints -0.57513 x 10^-8 for A10 of surface 1. With 10^-9 (embodiment 3 has -0.50266 x
  10^-9) the light on the axis meets within 0.3 at all positions; with 10^-8 it is off by up to 4.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
