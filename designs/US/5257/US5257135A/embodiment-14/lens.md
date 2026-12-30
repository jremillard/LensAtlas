# Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-14
- source: US5257135A
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 8 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d11 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 2 | 7.942 | 7 | 1 | 41.97783 |
| 2 | 50 | 4.9 | 15.228 | 4.212 | 4 | 2 | 51.20605 |
| 3 | 82.5 | 5.8 | 30.283 | 3 | 1 | 3 | 57.9149 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.323 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 51 | 10 | 1.67 / 57.07 | element 2 |
| 3 | 662.273 | 0.1 | air |  |
| 4 | 33.271 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 34.614 | d5 | air |  |
| 6 | 22.72 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 11.418 | 8 | air |  |
| 8 | -207.477 | 2 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 14.772 | 1.566 | air | asphere |
| 10 | 29.588 | 2 | 1.80518 / 25.43 | element 6, asphere |
| 11 | 808.662 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 15.08 | 8 | 1.4931 / 83.58 | element 7, asphere |
| 14 | -18.223 | d14 | air | asphere |
| 15 | 41.174 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 16 | 21.225 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.7223E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.0855E-05 | -4.8642E-07 | -1.2234E-09 | 1.0028E-11 | 1.228E-13 |
| 9 | 0 | 2.1348E-06 | -9.082E-09 | -5.7728E-11 | -2.8445E-13 | -1.0617E-15 |
| 10 | 0 | 2.9328E-05 | 1.1012E-07 | 8.1032E-10 | 1.4206E-12 | -3.7911E-14 |
| 11 | 0 | -2.5594E-05 | -2.2314E-07 | -1.9274E-09 | -4.8535E-12 | 3.3129E-14 |
| 13 | 0 | -3.048E-05 | -1.6447E-07 | -1.0615E-09 | -1.2352E-11 | -9.2825E-14 |
| 14 | 0 | 2.6167E-05 | 8.0291E-08 | -1.3279E-09 | -3.0354E-11 | -2.6509E-13 |
| 15 | 0 | -3.5017E-05 | -1.7316E-07 | -4.9302E-09 | -1.3495E-11 | 7.7195E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
