# Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-23
- source: US5257135A
- example: Embodiment 23 in text.md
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

| position | focal length | F-number | d5 | d11 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 0.5 | 6.644 | 7 | 40.48297 |
| 2 | 50 | 4.9 | 17.615 | 3.974 | 4 | 49.6547 |
| 3 | 82.5 | 5.8 | 33.381 | 3 | 1 | 57.13191 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.709 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 51 | 10 | 1.67 / 57.07 | element 2 |
| 3 | 488.577 | 0.1 | air |  |
| 4 | 34.192 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 35.939 | d5 | air |  |
| 6 | 22.823 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.428 | 7 | air |  |
| 8 | 3773.584 | 2 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 16.344 | 1.584 | air | asphere |
| 10 | 25.086 | 2 | 1.80515 / 25.43 | element 6, asphere |
| 11 | 109.599 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 13.814 | 8 | 1.4931 / 83.58 | element 7, asphere |
| 14 | -19.221 | 1 | air | asphere |
| 15 | 37.466 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 16 | 19.439 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.0833E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -8.3496E-06 | -4.7661E-07 | -1.0715E-09 | 1.1685E-11 | 1.3728E-13 |
| 9 | 0 | 1.6433E-06 | 1.194E-08 | 8.4074E-11 | 3.9897E-13 | 1.6964E-15 |
| 10 | 0 | 3.19E-05 | 8.8766E-08 | 6.1897E-10 | 2.9539E-13 | -4.3688E-14 |
| 11 | 0 | -2.8654E-05 | -1.985E-07 | -1.741E-09 | -3.8472E-12 | 3.7983E-14 |
| 13 | 0 | -3.341E-05 | -1.9936E-07 | -9.566E-10 | -9.9511E-12 | -7.1292E-14 |
| 14 | 0 | 3.177E-05 | 6.7516E-08 | -1.6717E-09 | -3.3929E-11 | -2.9236E-13 |
| 15 | 0 | -4.5926E-05 | -1.991E-07 | -5.039E-09 | -1.4139E-11 | 7.3896E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 23 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 14 is printed as +0.16717 x 10^-8. With the minus sign, as in embodiments 14 and 24,
  the light meets eight times better, so that is used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.022 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
