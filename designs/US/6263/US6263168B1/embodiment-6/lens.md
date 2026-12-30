# Eyepiece, 3 elements, 79.2 to 74.03 mm

- lens: US6263168B1/embodiment-6
- source: US6263168B1
- example: Embodiment 6, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 79.2 to 74.03
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece optical system for a
single lens reflex camera". It has 3 elements and 3 aspheric surfaces. The focal length is 79.2 to
74.03 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 77.86 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: object heights up to 19.9.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 79.2 | not given | not given | 1.362 | 2.853 |
| 2 | 82 | not given | not given | 0.5 | 3.715 |
| 3 | 74.03 | not given | not given | 3.238 | 0.977 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.274 | 1.8 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 79.392 | d2 | air |  |
| 3 | 19.975 | 3.85 | 1.49176 / 57.4 | element 2 |
| 4 | -29.243 | d4 | air | asphere |
| 5 | 25.74 | 5.3 | 1.52538 / 56.3 | element 3 |
| 6 | 15 | 15.23 | air | asphere |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 3.7E-06 | 5.92E-08 |
| 4 | 0 | 5.55E-05 | -5.24E-08 |
| 6 | 0 | -3.8E-05 | 3.41E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 79.2 | mm | 0.317 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 82 | mm | 0.41 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 74.03 | mm | 0.37 | printed | lens table of Embodiment 6 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.06 | printed | lens table of Embodiment 6 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -2 | 1/m | 0.06 | printed | lens table of Embodiment 6 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 1 | 1/m | 0.06 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the focusing screen of the camera. The three positions are three settings of the eyepiece,
  for -1, -2 and +1 dioptres (negative: the light comes as from an object in front of the eye).
- The patent gives the half apparent field, seen by the eye, as 15.0, 15.2 and 14.6 degrees, and the
  object height as 92 % of half the diagonal of the 24 mm x 36 mm picture.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
