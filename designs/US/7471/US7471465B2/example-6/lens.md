# Small fisheye lens, 5 elements, 0.63 mm, f/2.14

- lens: US7471465B2/example-6
- source: US7471465B2
- example: Example 6, tables 3, 4 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.63
- f_number: 2.14
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A small fisheye lens by Alps Electric from the patent "Optical apparatus", for cameras in cars and
for surveillance. It has 5 elements and sees 190 degrees horizontally.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.873 | 0.8 | 1.5251 / 56.3 | element 1 |
| 2 | 26.999 | 2.216 | air | asphere |
| 3 | 49.391 | 0.6 | 1.5251 / 56.3 | element 2 |
| 4 | 1.572 | 0.948 | air | asphere |
| 5 | -4.553 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.648 | 0.1 | air | asphere |
| 7 | 2.629 | 3 | 1.9068 / 21.2 | element 4 |
| 8 | 3.738 | 0.1 | air |  |
| 9 | 0.966 | 2 | 1.5891 / 61.2 | stop, element 5, asphere |
| 10 | -0.809 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 12 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 12.9992 | 6.383E-03 | -4.78E-05 | -1.819E-06 | 1.851E-07 |
| 4 | -2.5949 | -1.854E-02 | 8.039E-03 | 2.587E-03 | -4.816E-06 |
| 6 | -2.1167 | -3.109E-02 | -6.505E-03 | 2.853E-03 | 2.888E-04 |
| 9 | -0.9364 | -1.389E-01 | 6.319E-01 | -2.018E+00 | 0 |
| 10 | -1.8055 | 2.314E-01 | -3.721E-01 | 6.687E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.63 | mm | 0.01 | printed | lens table of Example 6, tables 3, 4 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 6 is printed as 6.505E-03. With it the light is spread over 17 µm at the edge of the
  picture, with -6.505E-03 over 1 to 2 µm. The minus sign is added here.
- The stop lies on surface 9: the text gives the distance from stop to lens as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
