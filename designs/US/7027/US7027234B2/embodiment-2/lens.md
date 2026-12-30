# Camera lens, 3 elements, 3.284 mm, f/2.8

- lens: US7027234B2/embodiment-2
- source: US7027234B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.284
- f_number: 2.8
- half_field_deg: 34.57
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Image-forming optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 3.284 mm at f/2.8, with a half field of 34.57
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air |  |
| 2 | infinity | 0.05 | air |  |
| 3 | -258.88 | 1.019 | 1.525 / 56.2 | element 1, asphere |
| 4 | -1.071 | 0.509602 | air | asphere |
| 5 | -0.554 | 0.4 | 1.607 / 27.59 | element 2, asphere |
| 6 | -0.794 | 0.785328 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | element 3 |
| 8 | infinity | 1.59707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.12087E-01 | -2.84251E-01 | 4.10484E-01 | -5.79496E-01 |
| 4 | -0.485346 | 8.96333E-03 | -2.125E-01 | 5.12558E-01 | -3.93624E-01 |
| 5 | -0.742558 | 2.43521E-01 | 1.26814E+00 | -1.22281E+00 | 4.78581E-01 |
| 6 | -0.981247 | 3.50296E-02 | 3.96295E-01 | -1.82694E-01 | -1.59512E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.284 | mm | 0.013 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.59707 | mm | 0.02 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 34.57 degrees as 2ω. It is taken as the half field.
- The focal length calculated from the table is 3.295 mm, the printed one 3.284 mm. The indices of
  the table seem to belong to another line of the spectrum than the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
