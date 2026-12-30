# Small fisheye lens, 5 elements, 0.48 mm, f/2.24

- lens: US7471465B2/example-15
- source: US7471465B2
- example: Example 15, tables 7, 8 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.48
- f_number: 2.24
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
| 1 | 15.458 | 0.8 | 1.5251 / 56.3 | element 1 |
| 2 | 4.691 | 2.753 | air | asphere |
| 3 | 42.181 | 0.6 | 1.5251 / 56.3 | element 2 |
| 4 | 1.519 | 1.62 | air | asphere |
| 5 | -25.338 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.469 | 0.444 | air | asphere |
| 7 | 2.558 | 4.3 | 1.9068 / 21.2 | element 4 |
| 8 | 8.657 | 0.239 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 0.891 | 1.151 | 1.5891 / 61.2 | element 5, asphere |
| 11 | -5 | 0.718 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.6673 | 5.912E-03 | -1.212E-05 | -3.094E-06 | 2.243E-09 |
| 4 | -1.8884 | 1.686E-02 | 2.943E-03 | 9.396E-05 | -1.017E-04 |
| 6 | -0.4719 | 1.215E-02 | -2.91E-03 | 4.902E-04 | -2.838E-04 |
| 10 | -0.5381 | -3.476E-02 | 3.167E-01 | -5.421E-01 | 0 |
| 11 | -154.8999 | 3.382E-01 | -5.465E-02 | 2.429E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.006 | printed | lens table of Example 15, tables 7, 8 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
