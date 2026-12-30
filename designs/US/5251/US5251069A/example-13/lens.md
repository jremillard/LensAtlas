# Small lens for an image sensor, 2 elements, 3.6 mm, f/2.8

- lens: US5251069A/example-13
- source: US5251069A
- example: Example 13, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.8
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: AI

## Description

A very small wide-angle lens by Asahi Kogaku (Pentax) for an image sensor: a negative front lens and
a thick positive lens, with a cover glass behind them. The light meets the image almost at a right
angle. 2 elements, 4 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.173 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.632 | 1.02 | 1.54510 / 54.3 | element 1, asphere |
| 2 | 3.959 | 3.235 | air | asphere |
| 3 | 2.119 | 5.496 | 1.54510 / 54.3 | element 2, asphere |
| 4 | -13.455 | 1.8 | air | asphere |
| 5 | infinity | 0.7 | 1.51633 / 64.1 | cover glass |
| 6 | infinity | 1.741 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.3561 | 8.68733E-03 | -2.69543E-04 | 5.01075E-06 |
| 2 | 0.5354 | -9.42661E-03 | 1.73404E-03 | -9.61295E-05 |
| 3 | -1.1624 | 8.05949E-04 | 4.47873E-04 | 0 |
| 4 | -1.3098 | 1.57393E-02 | 1.15998E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
