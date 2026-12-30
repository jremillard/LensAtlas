# Zoom lens, 9 elements, 6.5 to 13 mm, f/2.8 to 4

- lens: US6735020B2/example-3
- source: US6735020B2
- example: Numeric Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 13
- f_number: 2.8 to 4
- half_field_deg: 31.6 to 17.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 3 aspheric surfaces. The focal length is 6.5 to 13 mm at f/2.8 to 4, with a half
field of 31.6 to 17.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.8 | 31.6 | 11.16 | 2.68 | 5.11 | 1.481773 |
| 2 | 9.8 | not given | not given | 6.39 | 11.54 | 1.16 | 1.477119 |
| 3 | 13 | 4 | 17.1 | 1.93 | 13.96 | 2.01 | 1.476638 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.701 | 1 | 1.49171 / 57.4 | element 1 |
| 2 | 6.338 | 1.64 | air | asphere |
| 3 | 44.211 | 0.8 | 1.804 / 46.5 | element 2 |
| 4 | 7.579 | 0.89 | air |  |
| 5 | 9.062 | 2.2 | 1.58306 / 30.2 | element 3 |
| 6 | -52.336 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 6.295 | 2.2 | 1.49171 / 57.4 | element 4, asphere |
| 9 | -22.489 | 1.14 | air |  |
| 10 | -10.437 | 0.9 | 1.58306 / 30.2 | element 5 |
| 11 | 5.764 | 0.65 | air |  |
| 12 | 40.47 | 0.5 | 1.58306 / 30.2 | element 6 |
| 13 | 8.079 | 2 | 1.804 / 46.6 | element 7 |
| 14 | -11.487 | d14 | air |  |
| 15 | 18.841 | 1.6 | 1.49171 / 57.4 | element 8, asphere |
| 16 | -107.205 | d16 | air |  |
| 17 | infinity | 2.8 | 1.51633 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.84197E-03 | -6.49263E-04 | -8.82664E-07 | -6.81704E-07 | 1.92883E-08 | -3.72731E-10 |
| 8 | 0 | 1.81677E-02 | -6.77949E-05 | 5.27603E-06 | -4.38664E-08 | -2.03598E-09 | 0 |
| 15 | 0 | 0 | -2.77373E-04 | 2.57879E-05 | -1.85356E-06 | 4.94452E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.026 | printed | Numeric Example 3 in text.md |
| f_2 | focal length | position 2 | 9.8 | mm | 0.0392 | printed | Numeric Example 3 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | Numeric Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first aspheric coefficient (B) of surfaces 2, 8 and 15 belongs to h²: only then do the printed
  focal lengths follow, and the image stays in place. C to G then belong to h⁴ to h¹². In example 1
  the first coefficient belongs to h⁴.
- The table was read by an AI from the text of the patent and traced before it was taken.
