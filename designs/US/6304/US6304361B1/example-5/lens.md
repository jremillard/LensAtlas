# Film scanner lens with a turning mirror inside, effective f/5, example 5

- lens: US6304361B1/example-5
- source: US6304361B1
- example: Example 5, Table 5, in text.md
- type: scanner lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.06871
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
- Stop: surface 7.
- Numerical aperture at the object 0.06871.
- Field: object heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.696 | 2 | 1.68150 / 36.64 | asphere |
| 2 | 24.425 | 10 | 1.75450 / 51.57 |  |
| 3 | -26.322 | 0.3 | air |  |
| 4 | -44.259 | 4.24 | 1.83350 / 21.00 | asphere |
| 5 | -37.467 | 30 | air | asphere |
| 6 | infinity | 13 | air | place of the turning mirror |
| 7 | infinity | 4.5 | air | stop |
| 8 | 25.667 | 2 | 1.49310 / 83.58 |  |
| 9 | -33.243 | 0.1 | air |  |
| 10 | -33.114 | 2 | 1.74000 / 31.72 |  |
| 11 | 38.372 | 26.95 | air |  |
| 12 | 35.318 | 9.39 | 1.83350 / 21.00 |  |
| 13 | -105.833 | 0.5 | air |  |
| 14 | 35.293 | 11.64 | 1.61800 / 63.39 |  |
| 15 | -22.588 | 8 | 1.83350 / 21.00 |  |
| 16 | 19.38 | 29.23555 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.11429E-05 | 9.63751E-08 | -1.29163E-10 | -1.42112E-13 |
| 4 | 0 | 1.0595E-05 | -1.80739E-07 | 2.39531E-10 | -6.39703E-13 |
| 5 | 0 | 3.75908E-06 | -1.16478E-07 | 1.61783E-10 | -2.47865E-13 |
| 16 | 0 | 2.06279E-05 | -8.17264E-09 | 1.40698E-09 | -1.70768E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | size of the power of the first cemented lens divided by the power of the group in front of the mirror |  | 0.597 |  | 0.004388 | printed | table 6, condition 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror turns by up to 6.1 degrees to scan the film. It is drawn unfolded as a flat place
  without effect, so all distances are positive.
- Printed: ratio of the power of the first cemented lens to the power of the whole group in front of
  the mirror, 0.597 without its sign (table 6). The table gives 0.597.
- Aperture: calculated from the printed effective F-number 5 on the side of the sensor and the
  magnification of the table.
- Field: not printed. A film of 24 mm width is a guess that fits: up to 12 mm object height the
  picture is sharp, farther out it gets worse.
- The magnification is not printed. The table gives -0.6871, with the image 29.24 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
