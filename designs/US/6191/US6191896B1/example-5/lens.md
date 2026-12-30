# Zoom lens, 8 elements, 4.4 to 11 mm, f/2.8 to 4.6

- lens: US6191896B1/example-5
- source: US6191896B1
- example: Example 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 11
- f_number: 2.8 to 4.6
- half_field_deg: 36.05 to 16.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 4.4 to 11 mm at f/2.8 to 4.6,
with a half field of 36.05 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 36.05 | 1.1 | 7.65 | 0.7 | 2.8 | 0.8 | 3.084367 |
| 2 | 7.5 | not given | not given | 3.32 | 2.39 | 1.75 | 1.75 | 3.84 | 3.033874 |
| 3 | 11 | 4.6 | 16.2 | 2.36 | 0.8 | 2.7 | 0.8 | 6.38 | 2.962565 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.015 | 1 | 1.544274 / 64.4 | element 1 |
| 2 | 7.697 | d2 | air |  |
| 3 | 12.686 | 1 | 1.697 / 55.5 | element 2 |
| 4 | 3.883 | 1.32 | air |  |
| 5 | 8.543 | 1.36 | 1.847 / 23.8 | element 3, asphere |
| 6 | 10.008 | d6 | air |  |
| 7 | 14.544 | 1.45 | 1.487 / 70.4 | element 4 |
| 8 | -9.023 | 0.2 | air |  |
| 9 | 4.913 | 1.45 | 1.487 / 70.4 | element 5 |
| 10 | 35.093 | 0.7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -13.815 | 1 | 1.806672 / 25.9 | element 6 |
| 13 | 15.169 | d13 | air |  |
| 14 | 6.537 | 1.42 | 1.487 / 70.4 | element 7 |
| 15 | -23.648 | d15 | air | asphere |
| 16 | infinity | 3 | 1.51633 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 6.4909E-04 | 7.1748E-05 | -4.90624E-06 | 4.28163E-07 |
| 15 | 0 | 2.48016E-03 | 2.6701E-04 | -5.54809E-05 | 4.7009E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.03 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.044 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 15 is printed as 2.67010e+04 and was read as 2.67010e-04.
- The table was read by an AI from the text of the patent and traced before it was taken.
