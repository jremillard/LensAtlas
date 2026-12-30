# Two-lens disc objective, NA 0.75

- lens: US5880893A/example-4
- source: US5880893A
- example: Example 4
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9939
- numerical_aperture: 0.75
- wavelength_um: 0.65
- reading: AI

## Description

An objective for optical discs with a very thin cover of 0.1 mm. Two single lenses of plastic with
four aspheric surfaces share the work, which makes the numerical aperture of 0.75 possible. Light
goes through the disc, which is part of the table. From Sony.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.49085.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.21506 | 2 | 1.4885 | asphere |
| 2 | 13.17529 | 0.31 | air | asphere |
| 3 | 2.03612 | 1.23 | 1.4885 | asphere |
| 4 | 11.72249 | 1 | air | working distance, asphere |
| 5 | infinity | 0.1 | 1.581637 | disc, polycarbonate |

Materials are the index alone. The two lenses are PMMA.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.351183 | -9.67009E-04 | -6.17453E-05 | 2.63335E-06 | -2.51525E-06 |
| 2 | 29.59385 | 4.84804E-03 | -3.63148E-05 | 8.90286E-06 | -3.25249E-06 |
| 3 | -0.282955 | 2.031169E-03 | 1.46511E-04 | -3.35153E-04 | 1.07159E-04 |
| 4 | -100 | -1E-03 | -1E-03 | 2.90658E-03 | -9.44754E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9939 | mm | 0.012 | printed | data of the example |

## Printed but not compared

- Tables of the third-order aberrations of every surface, and the curves of the plots. See
  [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index 1.492 for PMMA, the value at the d line. At the wavelength of the
  design, 650 nm, it is 1.4885. With it the printed focal length and the focus in the disc come out,
  and the path difference falls from 0.5 to below 0.1 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
