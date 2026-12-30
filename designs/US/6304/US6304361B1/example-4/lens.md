# Film scanner lens with a turning mirror inside, effective f/5, example 4

- lens: US6304361B1/example-4
- source: US6304361B1
- example: Example 4, Table 4, in text.md
- type: scanner lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.06861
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
- Stop: surface 8.
- Numerical aperture at the object 0.06861.
- Field: object heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.661 | 2 | 1.67741 / 28.50 | asphere |
| 2 | 24.393 | 11 | 1.81600 / 46.57 |  |
| 3 | -28.809 | 0.75 | air |  |
| 4 | -26.02 | 3 | 1.75000 / 25.14 |  |
| 5 | 23.717 | 10 | 1.83350 / 21.00 |  |
| 6 | -49.166 | 30 | air | asphere |
| 7 | infinity | 13 | air | place of the turning mirror |
| 8 | infinity | 4.5 | air | stop |
| 9 | 25.882 | 3 | 1.61800 / 63.39 |  |
| 10 | -27.926 | 0.1 | air |  |
| 11 | -27.294 | 5 | 1.74000 / 31.72 |  |
| 12 | 29.115 | 32.17 | air |  |
| 13 | 32.811 | 4 | 1.83350 / 21.00 |  |
| 14 | -96.006 | 0.5 | air |  |
| 15 | 32.521 | 10.81 | 1.61800 / 63.39 |  |
| 16 | -21.874 | 4 | 1.83350 / 21.00 |  |
| 17 | 17.918 | 30.38626 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.04157E-06 | 6.94121E-09 | -3.17757E-11 | 1.62002E-13 |
| 6 | 0 | 6.28516E-07 | 4.83959E-09 | 6.47816E-12 | -8.36037E-15 |
| 17 | 0 | 1.28867E-05 | -5.2589E-08 | 1.53751E-09 | -1.73218E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | size of the power of the first cemented lens divided by the power of the group in front of the mirror |  | 1.659 |  | 0.008636 | printed | table 6, condition 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror turns by up to 6.1 degrees to scan the film. It is drawn unfolded as a flat place
  without effect, so all distances are positive.
- Printed: ratio of the power of the first cemented lens to the power of the whole group in front of
  the mirror, 1.659 without its sign (table 6). The table gives 1.659.
- Aperture: calculated from the printed effective F-number 5 on the side of the sensor and the
  magnification of the table.
- Field: not printed. A film of 24 mm width is a guess that fits: up to 12 mm object height the
  picture is sharp, farther out it gets worse.
- The magnification is not printed. The table gives -0.6861, with the image 30.39 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
