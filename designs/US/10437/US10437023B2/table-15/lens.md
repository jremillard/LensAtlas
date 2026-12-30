# Folded telephoto lens for a phone, 3 elements, 11 mm, f/2.4

- lens: US10437023B2/table-15
- source: US10437023B2
- example: Table 15, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.4
- half_field_deg: 11.45
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with three
refractive lenses". It has 3 elements with 5 aspheric surfaces. The focal length is 11 mm at f/2.4,
with a half field of 11.45 degrees. A prism bends the light by 90 degrees between the first lens and
the others. The path is drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6529 | air | stop |
| 2 | 4.1356 | 0.8829 | 1.545 / 56 | asphere |
| 3 | infinity | 2.4771 | 1.651 / 21.5 | plane plate |
| 4 | infinity | 2.4771 | 1.651 / 21.5 | plane plate |
| 5 | infinity | 0.6921 | air |  |
| 6 | -2.6294 | 0.6 | 1.651 / 21.5 | asphere |
| 7 | -8.7797 | 0.7258 | air | asphere |
| 8 | 3.0194 | 1.0417 | 1.585 / 29.9 | asphere |
| 9 | 4.4738 | 3.0988 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 11 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.27067E-04 | -3.44231E-05 | 0 | 0 | 0 | 0 |
| 6 | 0 | 3.77803E-02 | -2.77969E-03 | 1.2537E-03 | -5.73173E-04 | 1.1425E-04 | -8.90788E-06 |
| 7 | 0 | 9.36581E-03 | 7.36285E-03 | -1.49418E-03 | 2.45312E-04 | -4.74314E-05 | 2.64123E-06 |
| 8 | 0 | -3.64492E-02 | 6.81817E-03 | -1.21923E-03 | 3.0008E-04 | -6.16689E-05 | 4.64269E-06 |
| 9 | 0 | -1.98035E-02 | 9.64138E-04 | 3.31076E-04 | -2.93677E-06 | -2.4263E-05 | 2.84035E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.044 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the table the indices stand one row too low from surface 7 on (the glass would lie in the air
  spaces). They are moved up by one row; then focal length and image place come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
