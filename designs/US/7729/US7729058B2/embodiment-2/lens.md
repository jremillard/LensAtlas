# Zoom lens, 6 elements, 7 mm, f/2.85

- lens: US7729058B2/embodiment-2
- source: US7729058B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 2.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 7 mm at
f/2.85.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.375 | 0.9 | 1.8061 / 40.92 | element 1 |
| 2 | 5.749 | 2.08 | air | asphere |
| 3 | 9.939 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 19.633 | 16.8 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.733 | 2 | 1.58913 / 61.28 | element 3, asphere |
| 7 | -20.821 | 0.1 | air | asphere |
| 8 | 5.168 | 1.7 | 1.497 / 81.54 | element 4 |
| 9 | 7.903 | 0.5 | 2.00069 / 25.46 | element 5 |
| 10 | 3.793 | 4.51 | air |  |
| 11 | 21.078 | 1.7 | 1.52542 / 55.78 | element 6 |
| 12 | -42.921 | 4.54 | air |  |
| 13 | infinity | 0.86 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.352 | -1.27821E-04 | 3.81118E-07 | -1.53718E-07 |
| 6 | -0.663 | -2.8295E-04 | -1.04899E-06 | -1.26909E-06 |
| 7 | -0.563 | -3.61449E-05 | -1.05788E-05 | -5.36698E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
