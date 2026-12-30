# Small fisheye lens, 5 elements, 0.49 mm, f/2.9

- lens: US7471465B2/example-11
- source: US7471465B2
- example: Example 11, tables 5, 6 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.49
- f_number: 2.9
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
| 1 | 12.977 | 0.7 | 1.5251 / 56.3 | element 1 |
| 2 | 3.497 | 2.706 | air | asphere |
| 3 | -381.03 | 0.5 | 1.5251 / 56.3 | element 2 |
| 4 | 2.676 | 1 | air | asphere |
| 5 | 239.374 | 0.6 | 1.5251 / 56.3 | element 3 |
| 6 | 1.466 | 0.425 | air | asphere |
| 7 | 2.431 | 4.428 | 1.6073 / 26.6 | element 4, asphere |
| 8 | 7.565 | 0.05 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 0.985 | 1.71 | 1.5251 / 56.3 | element 5, asphere |
| 11 | -1.365 | 0.623 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.8611 | 6.034E-03 | -2.982E-05 | -4.066E-06 |
| 4 | 0.0655 | 9.444E-03 | 2.192E-04 | 2.688E-04 |
| 6 | -0.289 | 4.438E-03 | -5.356E-03 | -1.505E-03 |
| 7 | 0.8734 | 1.268E-02 | 2.411E-03 | -1.368E-03 |
| 10 | -1.0831 | -1.021E-02 | 2.07E-01 | -7.261E-01 |
| 11 | -2.4427 | 1.265E-01 | 3.396E-01 | 1.159E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.49 | mm | 0.006 | printed | lens table of Example 11, tables 5, 6 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
