# Zoom lens, 5 elements, 28.8 to 77.6 mm, f/4.8 to 13

- lens: US6707618B2/embodiment-1
- source: US6707618B2
- example: First Embodiment in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.6
- f_number: 4.8 to 13
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Variable magnification lens and camera having
the same". It has 5 elements and 2 aspheric surfaces. The focal length is 28.8 to 77.6 mm at f/4.8
to 13. The table gives 3 positions.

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
| 1 | 28.8 | 4.8 | 8.197 | 6.948 |
| 2 | 47.3 | 7.9 | 3.666 | 23.116 |
| 3 | 77.6 | 13 | 0.91 | 49.598 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.373 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | -22.5163 | 0.5 | air |  |
| 3 | 14.5794 | 2.3 | 1.57501 / 41.5 | element 2 |
| 4 | 48.1505 | 1.072 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 40.7368 | 3 | 1.58313 / 59.46 | element 3 |
| 7 | -16.6662 | d7 | air | asphere |
| 8 | -99.829 | 2.3 | 1.58423 / 30.49 | element 4, asphere |
| 9 | -83.3333 | 5.083 | air |  |
| 10 | -9.6 | 1.45 | 1.7725 / 49.6 | element 5 |
| 11 | -39.4624 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.0722E-04 | 2.7052E-06 | -2.1292E-08 | -2.7466E-11 |
| 8 | 0 | 6.0721E-05 | 1.203E-06 | -1.3046E-08 | 1.3242E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.948 | mm | 0.1728 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 47.3 | mm | 0.189 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.116 | mm | 0.2838 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.598 | mm | 0.4656 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
