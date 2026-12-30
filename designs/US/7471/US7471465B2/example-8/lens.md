# Small fisheye lens, 5 elements, 0.68 mm, f/3.26

- lens: US7471465B2/example-8
- source: US7471465B2
- example: Example 8, tables 3, 4 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.68
- f_number: 3.26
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
| 1 | 11.273 | 0.6 | 1.5251 / 56.3 | element 1 |
| 2 | 4.427 | 2.047 | air | asphere |
| 3 | -12.964 | 0.617 | 1.5251 / 56.3 | element 2 |
| 4 | 3.758 | 0.425 | air | asphere |
| 5 | -6.87 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.481 | 0.394 | air | asphere |
| 7 | 1.568 | 2 | 1.6073 / 26.6 | element 4, asphere |
| 8 | 2.791 | 0.259 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 0.954 | 1.976 | 1.5251 / 56.3 | element 5, asphere |
| 11 | -0.892 | 0.498 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.0267 | 8.705E-03 | -4.528E-05 | -2.289E-06 |
| 4 | -0.3662 | 9.131E-03 | -6.1E-04 | 8.233E-04 |
| 6 | -0.4033 | -1.157E-03 | -4.853E-03 | -7.421E-03 |
| 7 | 0.5682 | 2.767E-02 | -1.325E-02 | -1.92E-02 |
| 10 | -0.4523 | 3.225E-02 | -3.031E+00 | 1.724E+01 |
| 11 | -1.7323 | 9.519E-02 | 2.786E-01 | 5.991E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.68 | mm | 0.01 | printed | lens table of Example 8, tables 3, 4 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
