# Small camera lens, 4 elements, 4.9 mm, f/2.8

- lens: US7009784B2/embodiment-3
- source: US7009784B2
- example: Numerical data 3
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9
- f_number: 2.8
- half_field_deg: 31.0
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens of four elements for digital cameras and mobile phones. The stop lies between the first
and the second one. By Olympus, from the patent "Imaging optical system and electronic apparatus
using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -193.36 | 0.69 | 1.5831 / 59.4 | asphere |
| 2 | -3.28 | 0.05 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 4.47 | 0.64 | 1.5256 / 56.4 | asphere |
| 5 | 11.35 | 0.92 | air | asphere |
| 6 | -0.78 | 0.5 | 1.5839 / 30.2 | asphere |
| 7 | -1.38 | 0.05 | air | asphere |
| 8 | 2.84 | 2 | 1.5256 / 56.4 | asphere |
| 9 | 231.45 | 2.09 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -268500 | -6.2047E-02 | 2.8252E-03 |
| 2 | 0.66594 | -1.231E-02 | -5.3142E-04 |
| 4 | 7.5902 | 4.6552E-02 | -2.3834E-03 |
| 5 | 0 | -4.8378E-03 | -7.5951E-03 |
| 6 | -0.80643 | 2.2939E-01 | -3.7555E-02 |
| 7 | -0.8958 | 9.5163E-02 | 6.4385E-03 |
| 8 | -10.5 | 6.7626E-05 | 0 |
| 9 | -0 | 6.3357E-04 | -7.1839E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.0196 | printed | text before numerical data 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed too: 3 mm.
- The focal length calculated from the table is 4.933, 0.7 % above the printed 4.90. The radii have
  only two or three digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
