# Camera lens, 12 elements, 28.25 mm, f/2.04

- lens: US5559638A/embodiment-1
- source: US5559638A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.04
- half_field_deg: 38.03
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 12
elements and 1 aspheric surface. The focal length is 28.25 mm at f/2.04, with a half field of 38.03
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.03 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.5408 | 2.0821 | 1.816 / 46.62 | element 1 |
| 2 | 19.4886 | 7.9789 | air |  |
| 3 | 86.1171 | 3.501 | 1.80518 / 25.43 | element 2 |
| 4 | -200.9591 | 1.593 | air |  |
| 5 | 155.5767 | 1.8176 | 1.56873 / 63.16 | element 3 |
| 6 | 20.4973 | 7.7971 | air |  |
| 7 | -33.5471 | 1.8701 | 1.62588 / 35.7 | element 4 |
| 8 | -56.9362 | 0.15 | air |  |
| 9 | 32.1955 | 8.0695 | 1.816 / 46.62 | element 5 |
| 10 | -24.1592 | 1.7181 | 1.7552 / 27.51 | element 6 |
| 11 | -53.6837 | 3.9586 | air |  |
| 12 | 29.0462 | 2.6241 | 1.6727 / 32.1 | element 7 |
| 13 | 25.0542 | 3.0923 | air |  |
| 14 | infinity | 4.496 | air | stop |
| 15 | -15.7567 | 1.7821 | 1.7552 / 27.51 | element 8 |
| 16 | -21.3887 | 0.15 | air |  |
| 17 | -48.3373 | 1.9426 | 1.80518 / 25.43 | element 9 |
| 18 | -170.0088 | 0.5972 | air |  |
| 19 | -395.7774 | 2.8447 | 1.6779 / 55.33 | element 10 |
| 20 | -33.8506 | 0.749 | air | asphere |
| 21 | -60.2366 | 5.3706 | 1.7725 / 49.66 | element 11 |
| 22 | -17.5236 | 1.6794 | 1.7552 / 27.51 | element 12 |
| 23 | -25.788 | 37.0125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 1.8334E-05 | 3.0606E-08 | -5.2166E-11 | 1.6944E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.02 | printed | Embodiment 1 in text.md |
| f_rear | focal length of the rear unit (all surfaces behind the stop) |  | 51.27 | mm | 0.6 | printed | Embodiment 1 in text.md, f/f_R |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a distant object. The spaces after surfaces 4 and 20 become 0.465 and 1.803
  when the lens is focused at a magnification of -1/5.6.
- The rear unit has a calculated focal length of 50.8 mm; the printed ratio f/f_R = 0.551 gives 51.3
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
