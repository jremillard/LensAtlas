# Eyepiece, 3 elements, 82 to 75.53 mm

- lens: US6263168B1/embodiment-1
- source: US6263168B1
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 82 to 75.53
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece optical system for a
single lens reflex camera". It has 3 elements and 4 aspheric surfaces. The focal length is 82 to
75.53 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 77.72 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: object heights up to 19.9.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 82 | not given | not given | 1.479 | 2.926 |
| 2 | 85.52 | not given | not given | 0.676 | 3.729 |
| 3 | 75.53 | not given | not given | 3.215 | 1.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.54 | 2 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 241.887 | d2 | air | asphere |
| 3 | 20.74 | 4.021 | 1.49176 / 57.4 | element 2 |
| 4 | -28.888 | d4 | air | asphere |
| 5 | 28.394 | 5.5 | 1.58547 / 29.9 | element 3 |
| 6 | 17.613 | 15.23 | air | asphere |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.228E-05 | 6.083E-08 |
| 2 | 0 | 2.09E-05 | 0 |
| 4 | 0 | 3.98E-05 | -9.939E-09 |
| 6 | 0 | -8.289E-06 | 1.429E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 85.52 | mm | 0.43 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 75.53 | mm | 0.38 | printed | lens table of Embodiment 1 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.06 | printed | lens table of Embodiment 1 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -2 | 1/m | 0.06 | printed | lens table of Embodiment 1 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 1 | 1/m | 0.06 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the focusing screen of the camera. The three positions are three settings of the eyepiece,
  for -1, -2 and +1 dioptres (negative: the light comes as from an object in front of the eye).
- The patent gives the half apparent field, seen by the eye, as 14.9, 14.6 and 14.1 degrees, and the
  object height as 92 % of half the diagonal of the 24 mm x 36 mm picture.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
