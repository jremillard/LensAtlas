# Lens for visible and infrared light, 5 elements, 5.05 mm, f/1.8

- lens: US10809493B2/table-7
- source: US10809493B2
- example: Tables 7 and 8 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.05
- f_number: 1.8
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed lens for surveillance cameras by Rays Optics that keeps its focus from visible to infrared
light, with five lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.835 | 1.599 | 1.814 / 40.290 | asphere |
| 2 | 6.615 | 2.637 | air | asphere |
| 3 | -8.843 | 4.002 | 1.892 / 40.764 |  |
| 4 | -7.953 | 1.087 | air |  |
| 5 | 6.192 | 1.855 | 1.500 / 81.545 |  |
| 6 | -16.194 | 1.557 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.16 | 2.196 | 1.607 / 23.950 |  |
| 9 | -4.135 | 0.05 | air |  |
| 10 | -4.262 | 3.601 | 1.848 / 23.950 | asphere |
| 11 | 189.896 | 1.752 | air | asphere |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.985E-01 | -8.16E-03 | 4.406E-03 | -1.707E-03 | 2.074E-04 | -3.435E-04 | 1.389E-04 | -1.993E-05 | 9.736E-07 | 0 | 0 |
| 2 | 0 | 1.842E-01 | -1.631E-02 | 9.997E-03 | 2.789E-03 | -5.871E-03 | 3.932E-04 | 1.009E-03 | -3.423E-04 | 3.403E-05 | 0 | 0 |
| 10 | 0 | 0 | 0 | -2.932E-03 | 0 | 2.804E-04 | 0 | -2.247E-05 | 0 | 1.45E-06 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 | 3.674E-04 | 0 | -3.238E-05 | 0 | 3.104E-06 | -1.865E-07 | 4.632E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image is sharp on the axis and less so off it. Table 8 prints no fourth order term for surface
  11, though it has the higher ones; a number may be missing there.
- The table was read by an AI from the text of the patent and traced before it was taken.
