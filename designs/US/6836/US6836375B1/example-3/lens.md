# Zoom lens, 6 elements, 4.41 to 8.42 mm, f/2.88 to 3.86

- lens: US6836375B1/example-3
- source: US6836375B1
- example: Example 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 8.42
- f_number: 2.88 to 3.86
- half_field_deg: 37.2 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 6 elements and 3 aspheric surfaces. The focal length is 4.41 to 8.42 mm at
f/2.88 to 3.86, with a half field of 37.2 to 21.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.88 | 37.2 | 9.28 | 1.85 | 3.6 | 0.9900821 |
| 2 | 6.2351 | not given | not given | 4.94 | 2.97 | 4.78 | 0.99155 |
| 3 | 8.42 | 3.86 | 21.7 | 1.84 | 3.44 | 6.62 | 0.9822886 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.907 | 1.2 | 1.80238 / 40.8 | element 1 |
| 2 | 3.48 | 1.5 | air | asphere |
| 3 | 7.119 | 1.6 | 1.84666 / 23.9 | element 2 |
| 4 | 28.495 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 3.706 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -14.268 | 0.2 | air |  |
| 8 | -99.475 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 3.907 | d9 | air | asphere |
| 10 | 24.465 | 1.4 | 1.48749 / 70.2 | element 5 |
| 11 | -7.584 | d11 | air |  |
| 12 | infinity | 2.5 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.96126 | 3.35138E-03 | -7.71219E-05 | 9.68668E-07 | 1.6684E-08 |
| 6 | -0.0107763 | -6.66938E-04 | -9.9411E-05 | -7.73302E-06 | 7.39438E-08 |
| 9 | 0 | 5.49272E-03 | 3.911E-04 | -6.17978E-05 | 2.81159E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 8.42 | mm | 0.0337 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d9 at the shortest focal length is printed as 1.35. With 1.85 the printed
  focal length follows and the image stays in place at all positions; with 1.35 the focal length is
  4.326 and the image moves by 0.1 mm.
- Lost minus sign: `A6` of surface 2 is printed as 7.71219e-5. With the minus sign, as in the other
  examples, the spot of light away from the axis is 2 to 8 times smaller at both ends of the zoom
  range.
- The table was read by an AI from the text of the patent and traced before it was taken.
