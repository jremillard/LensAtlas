# Zoom lens, 5 elements, 36 to 68.6 mm, f/3.57 to 6.81

- lens: US6101045A/embodiment-1
- source: US6101045A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.6
- f_number: 3.57 to 6.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 36 to 68.6 mm at f/3.57 to 6.81. The table gives 3 positions.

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
| 1 | 36 | 3.57 | 12.976 | 6.686383 |
| 2 | 50 | 4.96 | 7.393 | 19.73444 |
| 3 | 68.6 | 6.81 | 3.5 | 37.07223 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.786 | 2.485 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 24.678 | 3.803 | air | asphere |
| 3 | 5035.754 | 3.854 | 1.5168 / 64.2 | element 2 |
| 4 | -13.438 | 1.261 | air |  |
| 5 | 35.223 | 1.261 | 1.5168 / 64.2 | element 3 |
| 6 | 90 | 2.028 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -30.316 | 3.397 | 1.5251 / 56.38 | element 4, asphere |
| 9 | -21.109 | 5.042 | air |  |
| 10 | -10.596 | 1.261 | 1.713 / 53.93 | element 5 |
| 11 | -37.363 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0015 | 0 | -2.4279759E-04 | 0 | -1.2102189E-06 | 0 | 2.9762773E-08 | 0 | -5.204757E-10 | 0 | 4.1344317E-12 | 0 |
| 2 | 0 | 0 | -2.1274712E-04 | 0 | -2.6432666E-07 | 0 | 8.7221156E-09 | 0 | 3.0952036E-10 | 0 | -5.2846106E-12 | 0 |
| 8 | 0 | 5.4419114E-05 | 4.8059016E-05 | 3.0448522E-06 | -6.8965777E-07 | -3.6342435E-08 | 4.2758928E-08 | -1.9327248E-09 | -2.8786801E-10 | -1.2610123E-12 | 2.4513587E-12 | -3.5116931E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
