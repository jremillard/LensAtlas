# Small fisheye lens, 5 elements, 0.48 mm, f/2.19

- lens: US7471465B2/example-18
- source: US7471465B2
- example: Example 18, tables 9, 10 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.48
- f_number: 2.19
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
| 1 | 16.024 | 0.8 | 1.5251 / 56.3 | element 1 |
| 2 | 9.741 | 2.692 | air | asphere |
| 3 | 95.87 | 0.6 | 1.5251 / 56.3 | element 2 |
| 4 | 2.075 | 1.711 | air | asphere |
| 5 | -12.586 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.583 | 0.315 | air | asphere |
| 7 | 2.577 | 3.003 | 1.9068 / 21.2 | element 4 |
| 8 | 4.131 | 1.5 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 1.141 | 2.047 | 1.5891 / 61.2 | element 5, asphere |
| 11 | -1.169 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.2769 | 5.222E-03 | -2.316E-05 | -2.582E-06 | 5.506E-08 |
| 4 | -5.2253 | 2.786E-03 | 1.632E-03 | 1.544E-04 | -3.246E-05 |
| 6 | -0.6251 | -1.62E-02 | -3.543E-03 | 1.214E-03 | -9.27E-05 |
| 10 | -0.5508 | -6.853E-02 | 2.573E-01 | -4.854E-01 | 0 |
| 11 | -4.1447 | 1.545E-01 | -2.089E-01 | 6.974E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.006 | printed | lens table of Example 18, tables 9, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
