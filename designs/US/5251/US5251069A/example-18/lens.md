# Small lens for an image sensor, 2 elements, 2.43 mm, f/4

- lens: US5251069A/example-18
- source: US5251069A
- example: Example 18, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 4.0
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A very small wide-angle lens by Asahi Kogaku (Pentax) for an image sensor: a negative front lens and
a thick positive lens, with a cover glass behind them. The light meets the image almost at a right
angle. 2 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.653 | 1 | 1.54510 / 54.3 | element 1, asphere |
| 2 | 2.503 | 3.402 | air | asphere |
| 3 | 2.031 | 3.888 | 1.54510 / 54.3 | element 2, asphere |
| 4 | -5.129 | 0.5 | air |  |
| 5 | infinity | 0.7 | 1.51633 / 64.1 | cover glass |
| 6 | infinity | 2.6064 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.0105 | 1.49108E-02 | -7.97289E-04 | 1.9363E-05 |
| 2 | -0.0132 | 1.51142E-03 | 5.4076E-03 | -1.65097E-04 |
| 3 | -0.9284 | 2.17473E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.0097 | printed | Table 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop on a plane on the image side of the lens and gives no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
