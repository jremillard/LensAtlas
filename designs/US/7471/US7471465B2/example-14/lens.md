# Small fisheye lens, 5 elements, 0.8 mm, f/2.89

- lens: US7471465B2/example-14
- source: US7471465B2
- example: Example 14, tables 7, 8 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 2.89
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
| 1 | 19.474 | 1.2 | 1.6968 / 55.5 | element 1 |
| 2 | 9.066 | 3.814 | air |  |
| 3 | 34.716 | 0.95 | 1.5251 / 56.3 | element 2, asphere |
| 4 | 6.328 | 2.751 | air | asphere |
| 5 | -11.118 | 0.85 | 1.5251 / 56.3 | element 3, asphere |
| 6 | 1.597 | 0.8 | air | asphere |
| 7 | 2.9 | 7 | 1.6073 / 26.6 | element 4, asphere |
| 8 | 3.339 | 0.1 | air | asphere |
| 9 | 1.424 | 2.95 | 1.5251 / 56.3 | stop, element 5, asphere |
| 10 | -1.575 | 0.69 | air | asphere |
| 11 | infinity | 0.5 | 1.5163 / 64.1 | cover glass |
| 12 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.831E-06 | -1.233E-06 | -1.587E-08 | 3.807E-10 |
| 4 | 0.4688 | 2.418E-03 | -3.278E-06 | 7.911E-06 | -7.313E-07 |
| 5 | 0 | -7.884E-04 | 2.45E-05 | 2.063E-06 | -9.015E-08 |
| 6 | -1.8539 | 1.912E-03 | 5.56E-04 | -6.488E-05 | 6.014E-06 |
| 7 | -0.1979 | 6.338E-04 | -2.622E-04 | -9.766E-06 | 0 |
| 8 | -11.7536 | 2.705E-02 | 3.756E-02 | -1.338E-02 | 0 |
| 9 | 1.3483 | -1.118E-01 | -1.379E-01 | 1.929E-01 | 0 |
| 10 | -0.9363 | 5.198E-02 | 1.666E-02 | -8.647E-03 | 7.173E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.01 | printed | lens table of Example 14, tables 7, 8 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on surface 9: the text gives the distance from stop to lens as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
