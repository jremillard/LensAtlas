# Zoom lens, 5 elements, 23.2 to 65.8 mm, f/5.65 to 9.68

- lens: US6185049B1/embodiment-6
- source: US6185049B1
- example: Embodiment 6 (table 6) in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 65.8
- f_number: 5.65 to 9.68
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 23.2 to 65.8 mm at f/5.65 to 9.68. The table gives 3
positions.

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

| position | focal length | F-number | d4 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 23.2 | 5.65 | 1.78 | 6.84 | 6.109778 |
| 2 | 43.8 | 7.4 | 6.31 | 2.87 | 19.71369 |
| 3 | 65.8 | 9.68 | 8.72 | 1.04 | 33.33664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.468 | 0.9 | 1.847616 / 26.95 | element 1 |
| 2 | -38.025 | 0.1 | air |  |
| 3 | 11.944 | 2.7 | 1.48749 / 70.44 | element 2 |
| 4 | -504.814 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | -9.182 | 0.71 | 1.48749 / 70.44 | element 3 |
| 7 | -11.987 | 1.55 | air |  |
| 8 | 85.452 | 5 | 1.48749 / 70.44 | element 4, asphere |
| 9 | -8.495 | d9 | air | asphere |
| 10 | -8.929 | 2.53 | 1.490781 / 67.96 | element 5, asphere |
| 11 | 20.059 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -2.43566E-04 | -1.15628E-05 | 1.3494E-06 | -1.10788E-07 | 4.26097E-09 |
| 9 | 0 | 2.76814E-04 | -1.02959E-05 | -1.90791E-07 | 1.88233E-08 | -2.36885E-10 |
| 10 | 0.4141 | 2.87997E-04 | -1.839E-05 | 8.20155E-07 | -2.0684E-08 | 2.32144E-10 |
| 11 | 0 | -2.69107E-04 | 1.67897E-06 | -6.58432E-09 | 3.78077E-12 | 6.84082E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | Embodiment 6 (table 6) in text.md |
| f_2 | focal length | position 2 | 43.8 | mm | 0.175 | printed | Embodiment 6 (table 6) in text.md |
| f_3 | focal length | position 3 | 65.8 | mm | 0.263 | printed | Embodiment 6 (table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon = 1 + K.
- The text prints 10^-'0 for the power of A12 of surface 9. It is 10^-10.
- The table was read by an AI from the text of the patent and traced before it was taken.
