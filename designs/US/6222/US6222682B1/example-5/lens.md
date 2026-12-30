# Camera lens, 2 elements, 3.82 mm, f/2.8

- lens: US6222682B1/example-5
- source: US6222682B1
- example: Example 5 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.8
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 3.82 mm at f/2.8, with a half field of 30.4 degrees.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.86 | 1.5 | 1.49194 / 57.8 | element 1, asphere |
| 2 | 7.824 | 1.2371 | air | asphere |
| 3 | infinity | 0.5 | air | stop |
| 4 | -30.404 | 1.5 | 1.49194 / 57.8 | element 2, asphere |
| 5 | -1.712 | 0 | air | asphere |
| 6 | infinity | 1.95 | 1.51633 / 64.2 | plate |
| 7 | infinity | 3.5295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.472089E-02 | -8.284209E-04 |
| 2 | 0 | 7.717637E-02 | 1.365282E-02 |
| 4 | 0 | -2.004708E-02 | 1.131735E-02 |
| 5 | -1 | -1.737578E-02 | 2.222821E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 3.5295 | mm | 0.02292 | printed | Example 5 in text.md |
| element_1 | focal length of element 1 |  | -12.25 | mm | 0.049 | printed | Example 5 in text.md |
| element_2 | focal length of element 2 |  | 3.63 | mm | 0.0145 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the focal length of the first lens as 12.25 mm without its minus sign; the table
  gives -12.25 mm.
- The text prints the field as "60.80"; it is read as 60.8 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
