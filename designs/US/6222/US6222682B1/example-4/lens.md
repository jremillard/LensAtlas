# Camera lens, 2 elements, 3.821 mm, f/2.8

- lens: US6222682B1/example-4
- source: US6222682B1
- example: Example 4 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.821
- f_number: 2.8
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 3.821 mm at f/2.8, with a half field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.951 | 2 | 1.49194 / 57.8 | element 1, asphere |
| 2 | 2.302 | 0.85 | air | asphere |
| 3 | infinity | 0 | air | aperture plate |
| 4 | 1.356 | 2.15 | 1.525 / 56 | element 2, asphere |
| 5 | -17.609 | 0.05 | air | asphere |
| 6 | infinity | 1 | air | stop |
| 7 | infinity | 1.95 | 1.51633 / 64.2 | plate |
| 8 | infinity | 1.1718 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 6.81241E-03 | -3.326511E-04 |
| 2 | -1.201277 | 1.743961E-02 | 9.791295E-03 |
| 4 | -0.296593 | -1.973814E-02 | 4.501952E-03 |
| 5 | 0 | 5.24018E-02 | 7.520394E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.821 | mm | 0.0153 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.1718 | mm | 0.022926 | printed | Example 4 in text.md |
| element_1 | focal length of element 1 |  | -4.02 | mm | 0.0161 | printed | Example 4 in text.md |
| element_2 | focal length of element 2 |  | 2.5 | mm | 0.05 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
