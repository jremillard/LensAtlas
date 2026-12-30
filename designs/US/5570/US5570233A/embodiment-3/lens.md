# Zoom lens, 10 elements, 8.2 to 80 mm, f/1.85 to 2.95

- lens: US5570233A/embodiment-3
- source: US5570233A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2 to 80
- f_number: 1.85 to 2.95
- half_field_deg: 27 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 10
elements and 3 aspheric surfaces. The focal length is 8.2 to 80 mm at f/1.85 to 2.95, with a half
field of 27 to 3 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.2 | 1.85 | 27 | 1 | 12.31 | 7.891 | 4.636 | 6.641 | 2.005314 |
| 2 | 25.612 | not given | 9.3 | 19.409 | 4.8 | 4 | 5.4 | 9.768 | 2.004771 |
| 3 | 80 | 2.95 | 3 | 31.267 | 1 | 2 | 16.168 | 1 | 2.005923 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.14 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 33.7579 | 4.2 | 1.56873 / 63.16 | element 2 |
| 3 | -5674.2766 | 0.15 | air |  |
| 4 | 32.7237 | 3.4 | 1.63854 / 55.38 | element 3 |
| 5 | 128.2877 | d5 | air |  |
| 6 | 85.8683 | 1 | 1.85026 / 32.28 | element 4 |
| 7 | 7.4123 | 3 | air |  |
| 8 | -13.701 | 1 | 1.48749 / 70.2 | element 5 |
| 9 | 9.9296 | 3 | 1.80518 / 25.43 | element 6 |
| 10 | -172.7422 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 8.9287 | 4.1 | 1.58913 / 61.18 | element 7, asphere |
| 13 | 1175.1078 | 0.15 | air |  |
| 14 | 15.2025 | 2.3 | 1.48749 / 70.2 | element 8 |
| 15 | 93.2588 | 0.15 | air |  |
| 16 | 16.0586 | 0.9 | 1.84666 / 23.78 | element 9 |
| 17 | 6.5439 | d17 | air |  |
| 18 | 10.4064 | 3.5 | 1.48749 / 70.2 | element 10, asphere |
| 19 | -101.7286 | d19 | air |  |
| 20 | infinity | 5.55 | 1.51633 / 64.15 | plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 4.1549E-05 | -4.5707E-06 | 2.3628E-07 | -3.773E-09 |
| 12 | 0 | -1.5559E-04 | -1.0489E-06 | -1.5414E-09 | -2.8881E-10 |
| 18 | 0 | -6.4665E-05 | -3.2357E-06 | 1.1063E-07 | -1.2647E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2 | mm | 0.0328 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 25.612 | mm | 0.36 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 25.612, but follows as 25.30 from the distances. The image
  stays in place within 0.002 mm at all three positions, so the distances are right and the printed
  value is nominal.
- The table was read by an AI from the text of the patent and traced before it was taken.
