# Camera lens, 4 elements, 1 mm

- lens: US3998527A/embodiment-5
- source: US3998527A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A short wide-angle lens by Olympus for a small camera, in numbers for a focal length of 1. A
cemented doublet, a single positive lens and a hollow negative lens near the film, which makes the
whole lens shorter than its focal length. One face of the last lens is aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0494 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.21735 | 0.1017 | 1.6228 / 57.1 | element 1 |
| 2 | -0.37831 | 0.0145 | 1.834 / 37.2 | element 2 |
| 3 | 0.36612 | 0.0988 | air |  |
| 4 | 0.99655 | 0.0494 | 1.62374 / 47.1 | element 3 |
| 5 | -0.45257 | 0.1017 | air |  |
| 6 | -0.16614 | 0.0436 | 1.51633 / 64.2 | element 4, asphere |
| 7 | -0.46848 | 0.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.003E+00 | -7.941E+02 | 6.248E+04 | -3.443E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.493 | mm | 0.006 | printed | Embodiment 5 in text.md |
| f1 | focal length of the first component | d line | 1.719 | mm | 0.006 | printed | below the table of Embodiment 5 |
| f3 | focal length of the third component | d line | -0.524 | mm | 0.004 | printed | below the table of Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1. The aspheric terms E, F, G and H of surface
  6 stand behind the table (powers 4, 6, 8 and 10).
- The printed telephoto ratio, 0.902, is the length from the first surface to the image; the table
  gives 0.9027.
- The stop lies between the first and the second component (surfaces 3 and 4); the patent does not
  tell where, so the middle of the space is used. The field is 62 degrees or more.
- The patent prints d4 = 0.494, ten times too thick. All other embodiments have about 0.049, and
  with 0.0494 the focal length, the image distance and the telephoto ratio agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
