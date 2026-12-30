# Film scanner lens with a turning mirror inside, effective f/5, example 3

- lens: US6304361B1/example-3
- source: US6304361B1
- example: Example 3, Table 3, in text.md
- type: scanner lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.06782
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Minolta for a fast film scanner. A turning mirror stands in the middle of the lens and
moves the picture of the film over a line sensor. The lenses in front of the mirror have one or more
aspheric faces, which keep the picture sharp while the mirror turns. Many cemented lenses of special
glasses bring all colors to the same place, so no color prism is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.06782.
- Field: object heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -226.684 | 2.99 | 1.80518 / 25.46 | asphere |
| 2 | 21.005 | 12.44 | 1.75450 / 51.57 |  |
| 3 | -38.097 | 1.09 | air |  |
| 4 | -29.576 | 8 | 1.75000 / 25.14 |  |
| 5 | 50.853 | 17.65 | 1.83350 / 21.00 |  |
| 6 | -45.558 | 0.5 | air |  |
| 7 | 22.253 | 5.82 | 1.83350 / 21.00 |  |
| 8 | 18.919 | 30 | air | asphere |
| 9 | infinity | 13 | air | place of the turning mirror |
| 10 | infinity | 4.5 | air | stop |
| 11 | 23.634 | 7.06 | 1.61800 / 63.39 |  |
| 12 | -54.36 | 0.1 | air |  |
| 13 | -46.426 | 3.33 | 1.80835 / 22.60 |  |
| 14 | 23.651 | 18.39 | air |  |
| 15 | 68.159 | 9.1 | 1.83350 / 21.00 |  |
| 16 | -47.259 | 6.02 | air |  |
| 17 | 26.539 | 12 | 1.61800 / 63.39 |  |
| 18 | -27.787 | 4 | 1.84666 / 23.82 |  |
| 19 | 20.757 | 26.02458 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.03955E-06 | 1.29925E-09 | 5.40013E-12 | -3.21841E-15 |
| 8 | 0 | -3.96735E-07 | -2.24194E-09 | 2.09523E-11 | -6.26894E-14 |
| 19 | 0 | 1.30776E-06 | -2.39232E-08 | 9.13792E-11 | -1.18242E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | size of the power of the first cemented lens divided by the power of the group in front of the mirror |  | 1.233 |  | 0.006932 | printed | table 6, condition 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror turns by up to 6.1 degrees to scan the film. It is drawn unfolded as a flat place
  without effect, so all distances are positive.
- Printed: ratio of the power of the first cemented lens to the power of the whole group in front of
  the mirror, 1.233 without its sign (table 6). The table gives 1.233.
- Aperture: calculated from the printed effective F-number 5 on the side of the sensor and the
  magnification of the table.
- Field: not printed. A film of 24 mm width is a guess that fits: up to 12 mm object height the
  picture is sharp, farther out it gets worse.
- The magnification is not printed. The table gives -0.6782, with the image 26.02 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
