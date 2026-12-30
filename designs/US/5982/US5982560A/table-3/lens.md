# Zoom lens, 5 elements, 39.3 to 67.41 mm, f/5 to 8.57

- lens: US5982560A/table-3
- source: US5982560A
- example: TABLE 3 and TABLE 4 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.3 to 67.41
- f_number: 5 to 8.57
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Samsung for a compact camera, 39.3 to 67.41 mm. A positive group of three
lenses stands in front of a negative group of two; the fourth lens is plastic with one aspheric
surface.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 39.3 | 5 | 9.8 | 11.76 |
| 2 | 67.41 | 8.57 | 2.2 | 40.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.652 | 2.08 | 1.57502 / 41.31 | element 1 |
| 2 | -755.662 | 0.58 | air |  |
| 3 | -21.385 | 3 | 1.74002 / 28.16 | element 2 |
| 4 | 11.756 | 1.05 | air |  |
| 5 | 20.989 | 4.2 | 1.65128 / 38.32 | element 3 |
| 6 | -13.322 | 1.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -24.627 | 1.88 | 1.59048 / 39.69 | element 4, asphere |
| 9 | -18.761 | 4.41 | air |  |
| 10 | -9.769 | 1.2 | 1.7859 / 43.93 | element 5 |
| 11 | -23.877 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -10.2495280052 | -5.999599299883E-06 | 8.302845422245E-07 | 1.513660454089E-08 | -2.035438140845E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.1 | printed | TABLE 3 and TABLE 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.76 | mm | 0.03 | printed | TABLE 3 and TABLE 4 in text.md |
| f_2 | focal length | position 2 | 67.41 | mm | 0.1 | printed | TABLE 3 and TABLE 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.19 | mm | 0.03 | printed | TABLE 3 and TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
