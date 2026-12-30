# Zoom lens for video cameras, 10 elements, 5.1 to 48.7 mm, f/2.54 to 4.1

- lens: US6191895B1/example-3
- source: US6191895B1
- example: Example 3, table 3, in text.md
- type: zoom lens for video cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.54 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 10
elements and 5 aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.54 to 4.1. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.54 | 0.5 | 9.91 | 5.43 | 4.129577 |
| 2 | 16 | 3.3 | 10.75 | 4.22 | 5.73 | 8.175311 |
| 3 | 48.7 | 4.1 | 17.4 | 0.1 | 6.85 | 11.66784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.059 | 0.6 | 1.7985 / 22.6 | element 1 |
| 2 | 22.737 | 2.77 | 1.606702 / 58.55 | element 2 |
| 3 | -419.738 | 0.1 | air |  |
| 4 | 20.512 | 1.85 | 1.533514 / 64.67 | element 3 |
| 5 | 58.529 | d5 | air |  |
| 6 | 52.394 | 0.6 | 1.507482 / 67.68 | element 4, asphere |
| 7 | 5.322 | 4.19 | air |  |
| 8 | -5.595 | 0.6 | 1.753925 / 51.59 | element 5 |
| 9 | 12.917 | 1.09 | 1.825096 / 23.28 | element 6 |
| 10 | -23.539 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.654 | 1.68 | 1.67839 / 54.56 | element 7, asphere |
| 13 | -41.032 | 0.65 | air | asphere |
| 14 | 22.164 | 0.67 | 1.848015 / 28.52 | element 8 |
| 15 | 4.767 | 0.16 | air |  |
| 16 | 5.144 | 1.75 | 1.48749 / 70.44 | element 9 |
| 17 | -13.551 | d17 | air |  |
| 18 | -27.889 | 2 | 1.7545 / 51.57 | element 10, asphere |
| 19 | -27.895 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.48396E-04 | -5.01115E-06 | 3.25987E-07 | -1.00002E-08 | 1.49735E-10 |
| 12 | 0 | -4.31369E-04 | -5.88931E-06 | -2.7622E-07 | -1.5291E-08 | -8.02704E-10 |
| 13 | 0 | 4.58274E-04 | -3.71803E-06 | -1.61314E-07 | -1.21915E-08 | -2.76871E-10 |
| 18 | 0 | -2.35216E-03 | -1.16054E-04 | 3.75885E-06 | -7.41101E-07 | 1.09257E-08 |
| 19 | 0 | -1.89209E-03 | -2.32398E-05 | -3.46526E-06 | 3.73703E-07 | -1.39853E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0484 | printed | Example 3, table 3, in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.152 | printed | Example 3, table 3, in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.463 | printed | Example 3, table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A glass plate 3.40 mm thick stands behind the last space (surfaces 20 and 21, a filter in front of
  the sensor). The patent prints no index for it, so it is left out here.
- Example 2 is left out: its focal lengths come out 4 to 9 % too short and the image wanders by 3.6
  mm, no single number explains it.
- **Doubtful values:** all focal lengths come out 0.5 to 0.8 % too short. One slightly wrong number
  in the third unit would explain it (for example radius 13, -42.032 for -41.032), the text does not
  decide it. The numbers are as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
