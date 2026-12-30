# Zoom lens for video cameras, 10 elements, 5.1 to 48.7 mm, f/2.45 to 4.1

- lens: US6191895B1/example-4
- source: US6191895B1
- example: Example 4, table 4, in text.md
- type: zoom lens for video cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.45 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 10
elements and 5 aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.45 to 4.1. The table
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
| 1 | 5.1 | 2.45 | 0.5 | 9.79 | 5.81 | 3.7484 |
| 2 | 16 | 3.28 | 12.1 | 3.88 | 6.3 | 8.071297 |
| 3 | 48.7 | 4.1 | 20.62 | 0.1 | 7.84 | 11.3272 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.002 | 0.6 | 1.847692 / 27.24 | element 1 |
| 2 | 24.388 | 2.67 | 1.560764 / 62.06 | element 2 |
| 3 | -401.239 | 0.1 | air |  |
| 4 | 21.692 | 2.17 | 1.48749 / 70.44 | element 3 |
| 5 | 91.819 | d5 | air |  |
| 6 | 46.396 | 0.6 | 1.48749 / 70.44 | element 4, asphere |
| 7 | 5.515 | 4.44 | air |  |
| 8 | -5.76 | 0.6 | 1.7545 / 51.57 | element 5 |
| 9 | 15.078 | 1.02 | 1.7985 / 22.6 | element 6 |
| 10 | -21.876 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.692 | 1.48 | 1.676812 / 54.64 | element 7, asphere |
| 13 | -39.99 | 0.73 | air | asphere |
| 14 | 21.625 | 0.64 | 1.848032 / 28.59 | element 8 |
| 15 | 4.759 | 0.15 | air |  |
| 16 | 5.165 | 1.7 | 1.48749 / 70.44 | element 9 |
| 17 | -13.351 | d17 | air |  |
| 18 | -41.031 | 2 | 1.836392 / 41.22 | element 10, asphere |
| 19 | -44.104 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.27016E-04 | -4.67858E-06 | 3.36614E-07 | -9.91892E-09 | 1.39748E-10 |
| 12 | 0 | -4.285E-04 | -5.56963E-06 | -2.02536E-07 | -9.89528E-08 | -1.01218E-10 |
| 13 | 0 | 4.56668E-04 | -3.40927E-06 | -1.19646E-07 | -8.4034E-09 | -1.30026E-10 |
| 18 | 0 | -2.35236E-03 | -1.12583E-04 | 3.65821E-06 | -7.05064E-07 | 3.09184E-08 |
| 19 | 0 | -2.02065E-03 | -2.45628E-05 | -3.074E-06 | 4.08089E-07 | -1.33815E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | Example 4, table 4, in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Example 4, table 4, in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | Example 4, table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A glass plate 3.40 mm thick stands behind the last space (surfaces 20 and 21, a filter in front of
  the sensor). The patent prints no index for it, so it is left out here.
- Example 2 is left out: its focal lengths come out 4 to 9 % too short and the image wanders by 3.6
  mm, no single number explains it.
- A8 of surface 13 is damaged in the text ("-1.i9646 x 10^-7") and read as -1.19646 x 10^-7. The
  picture is sharp with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
