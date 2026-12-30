# Eyepiece, 4 elements, 82 mm

- lens: US6253033B1/embodiment-3
- source: US6253033B1
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 82 to 74.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece optical system for a
single lens reflex camera". It has 4 elements and 4 aspheric surfaces. The focal length is 82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 78.69 from surface 1.
- Stop: surface 9.
- Aperture: not given. No expected value depends on it. Use an exit pupil of 4 mm for drawings.
- Field: object heights up to 20.1.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d2 | d4 |
|---|---|---|---|
| 1 | 82 | 1.193 | 1.813 |
| 2 | 86.26 | 0.5 | 2.506 |
| 3 | 74.6 | 2.606 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.812 | 2 | 1.58547 / 29.9 | element 1, asphere |
| 2 | -63.479 | d2 | air |  |
| 3 | 48.814 | 3.518 | 1.58547 / 29.9 | element 2 |
| 4 | -22.889 | d4 | air | asphere |
| 5 | 17.446 | 3.371 | 1.49176 / 57.4 | element 3 |
| 6 | -47.478 | 1.343 | air | asphere |
| 7 | -46.345 | 1.2 | 1.58547 / 29.9 | element 4 |
| 8 | 15.409 | 15.23 | air | asphere |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 9.066E-06 |
| 4 | 0 | 1.273E-05 |
| 6 | 0 | 1.882E-05 |
| 8 | 0 | -9.979E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 86.26 | mm | 0.345 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 74.6 | mm | 0.298 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: calculated from the printed half angle at the eye, 14.5 degrees at position 1.
- The light leaves with a convergence of -1.00, -1.99, 0.99 dioptres at the three positions (1/m;
  negative: as from an object in front of the eye). The patent prints -1.0, -2.0 and +1.0.
- Stop: the patent gives an eye relief of 15.23, the distance from surface 8 to the eye.
- The distance d0 of the object is printed as 76.69. With 78.69 the three printed dioptres come out,
  with 76.69 they would be -1.34, -2.34 and +0.66. So 78.69 is taken.
