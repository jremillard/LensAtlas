# Eyepiece, 4 elements, 82 mm

- lens: US6253033B1/embodiment-2
- source: US6253033B1
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 82 to 74.93
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece optical system for a
single lens reflex camera". It has 4 elements and 3 aspheric surfaces. The focal length is 82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 76.05 from surface 1.
- Stop: surface 9.
- Aperture: not given. No expected value depends on it. Use an exit pupil of 4 mm for drawings.
- Field: object heights up to 20.1.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d4 | d6 |
|---|---|---|---|
| 1 | 82 | 1.26 | 2.19 |
| 2 | 85.95 | 0.44 | 3.01 |
| 3 | 74.93 | 2.95 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.437 | 2.45 | 1.49176 / 57.4 | element 1, asphere |
| 2 | 109.333 | 1.647 | air |  |
| 3 | -34.76 | 1.5 | 1.58547 / 29.9 | element 2 |
| 4 | 32.377 | d4 | air |  |
| 5 | 30.009 | 2.81 | 1.58547 / 29.9 | element 3 |
| 6 | -42.063 | d6 | air | asphere |
| 7 | 18.384 | 3.374 | 1.58547 / 29.9 | element 4 |
| 8 | 16.5 | 15.23 | air | asphere |
| 9 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 8.446E-06 |
| 6 | 0 | 6.193E-07 |
| 8 | 0 | 1.873E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 85.95 | mm | 0.344 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 74.93 | mm | 0.3 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent gives an eye relief of 15.23, the distance from surface 8 to the eye.
- Field: calculated from the printed half angle at the eye, 14.5 degrees at position 1.
- The light leaves with a convergence of -1.00, -1.99, 0.99 dioptres at the three positions (1/m;
  negative: as from an object in front of the eye). The patent prints -1.0, -2.0 and +1.0.
