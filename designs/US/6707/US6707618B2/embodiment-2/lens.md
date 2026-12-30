# Zoom lens, 5 elements, 28.8 to 77.6 mm, f/4.6 to 12.5

- lens: US6707618B2/embodiment-2
- source: US6707618B2
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.6
- f_number: 4.6 to 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Variable magnification lens and camera having
the same". It has 5 elements and 2 aspheric surfaces. The focal length is 28.8 to 77.6 mm at f/4.6
to 12.5. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 28.8 | 4.6 | 8.528 | 7.322 |
| 2 | 47.3 | 7.6 | 4.039 | 23.729 |
| 3 | 77.6 | 12.5 | 1.31 | 50.602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.0124 | 1.861 | 1.48749 / 70.23 | element 1 |
| 2 | 53.5179 | 1.576 | air |  |
| 3 | -10.7196 | 1.5 | 1.84666 / 23.78 | element 2 |
| 4 | -15.7697 | 1.2 | air |  |
| 5 | infinity | 1.823 | air | stop |
| 6 | 41.2692 | 4 | 1.58313 / 59.46 | element 3 |
| 7 | -12.9776 | d7 | air | asphere |
| 8 | -39.9742 | 2.3 | 1.52542 / 55.78 | element 4, asphere |
| 9 | -32.0713 | 4.2 | air |  |
| 10 | -9.95 | 1.45 | 1.741 / 52.64 | element 5 |
| 11 | -61.2523 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.916 | 4.0349E-05 | 2.5518E-08 | 8.4074E-10 |
| 8 | 0 | 8.9817E-05 | 4.9991E-07 | 2.3762E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.322 | mm | 0.1728 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 47.3 | mm | 0.189 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.729 | mm | 0.2838 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.602 | mm | 0.4656 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
