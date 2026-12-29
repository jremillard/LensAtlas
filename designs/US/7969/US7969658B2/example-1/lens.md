# Eyepiece, 3 elements, 24.916 mm

- lens: US7969658B2/example-1
- source: US7969658B2
- example: Example 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.916
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Imaging Corp. from the patent "Eyepiece optical system and electronic view
finder incorporating the same". It has 3 elements and 4 aspheric surfaces. The focal length is
24.916 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 2 | infinity | 3.2188 | air |  |
| 3 | -25.2482 | 2.5 | 1.52542 / 55.78 | element 1, asphere |
| 4 | -16.7195 | 11.36153 | air |  |
| 5 | -5.8301 | 1.8 | 1.58423 / 30.49 | element 2, asphere |
| 6 | -21.052 | 0.767 | air |  |
| 7 | 20.0277 | 5.5 | 1.52542 / 55.78 | element 3, asphere |
| 8 | -9.1323 | 0.7139 | air | asphere |
| 9 | infinity | 1 | 1.51633 / 64.14 |  |
| 10 | infinity | 26.4537 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -11.1683 | 4.9071E-05 | 1.8056E-06 | -1.9065E-08 |
| 5 | -0.5995 | -1.5483E-04 | -5.2824E-06 | -1.3779E-08 |
| 7 | -8.6058 | -2.8539E-05 | 3.9365E-07 | 4.452E-10 |
| 8 | -1.8699 | -1.2667E-04 | 2.3649E-07 | 5.2496E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.915539 | mm | 0.0997 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07969658-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also has an eye point 10.63 behind the last surface. Its focal lengths for Example 1
  are 24.521, 24.175 and 24.916, depending on the setting.
- The patent also prints this space for other eye settings. Only the second column is used here: d4
  = 9.8474, 11.36153, 8.47821.
- Field: the patent prints 6 as the largest height on the display, for light from the display to the
  eye. The light comes from infinity on the side of the display here, so this height is not a field
  of this setup.
- Aperture: the patent prints a pupil diameter of 8 at the eye, behind the last surface. For the
  same reason it is not the entrance pupil of this setup.
