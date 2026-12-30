# Small fisheye lens, 5 elements, 0.48 mm, f/2.16

- lens: US7471465B2/example-9
- source: US7471465B2
- example: Example 9, tables 3, 4 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.48
- f_number: 2.16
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
| 1 | 17.435 | 0.8 | 1.5251 / 56.3 | element 1 |
| 2 | 5.798 | 2.749 | air | asphere |
| 3 | 48.856 | 0.6 | 1.5251 / 56.3 | element 2 |
| 4 | 1.482 | 1.496 | air | asphere |
| 5 | -11.157 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.579 | 0.234 | air | asphere |
| 7 | 2.503 | 4.3 | 1.9068 / 21.2 | element 4 |
| 8 | 3.628 | 0.05 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 0.952 | 1.626 | 1.5891 / 61.2 | element 5, asphere |
| 11 | -1.219 | 0.698 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.0725 | 6.017E-03 | -6.593E-06 | -2.872E-06 | 1.703E-08 |
| 4 | -1.9106 | 1.443E-02 | 2.026E-03 | 1.312E-04 | -3.617E-05 |
| 6 | -0.6051 | -9.441E-03 | -4.057E-03 | 1.013E-03 | -9.762E-05 |
| 10 | -0.9132 | -1.158E-01 | 5.043E-01 | -8.537E-01 | 0 |
| 11 | -1.7112 | 1.911E-01 | -1.687E-01 | 8.176E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.006 | printed | lens table of Example 9, tables 3, 4 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
