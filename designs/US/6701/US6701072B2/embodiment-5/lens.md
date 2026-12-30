# Zoom lens, 7 elements, 28.97 to 96.5 mm, f/5.8 to 12

- lens: US6701072B2/embodiment-5
- source: US6701072B2
- example: Numerical Data 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 96.5
- f_number: 5.8 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.97 to 96.5 mm at f/5.8 to 12. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.97 | 5.8 | 4.2 | 9.81 | 6.867195 |
| 2 | 52.87 | 8 | 10.65 | 5.25 | 22.5097 |
| 3 | 96.5 | 12 | 15.04 | 2.3 | 49.95579 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39 | 1.18 | 1.80518 / 25.42 | element 1 |
| 2 | -103.1705 | 0.15 | air |  |
| 3 | 22.2787 | 2.7126 | 1.51823 / 58.9 | element 2 |
| 4 | -108.8075 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | -13.03 | 1.8 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -325.7145 | 4.25 | 1.56732 / 42.84 | element 4 |
| 8 | -13.1713 | 0.2165 | air |  |
| 9 | 52.6735 | 2.9578 | 1.48749 / 70.23 | element 5 |
| 10 | -13.2575 | d10 | air |  |
| 11 | -26.75 | 2.2 | 1.52542 / 55.78 | element 6, asphere |
| 12 | -29.5301 | 3.5002 | air |  |
| 13 | -11.3172 | 1.55 | 1.804 / 46.57 | element 7 |
| 14 | -92.1889 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.5082E-04 | -1.9799E-06 | 8.0553E-08 | -7.0926E-09 |
| 11 | -1.0728 | 7.487E-05 | 3.7173E-07 | -3.8027E-09 | 4.3625E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | Numerical Data 5 in text.md |
| f_2 | focal length | position 2 | 52.87 | mm | 0.211 | printed | Numerical Data 5 in text.md |
| f_3 | focal length | position 3 | 96.5 | mm | 0.386 | printed | Numerical Data 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
