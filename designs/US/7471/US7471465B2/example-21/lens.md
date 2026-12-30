# Small fisheye lens, 5 elements, 0.48 mm, f/2.18

- lens: US7471465B2/example-21
- source: US7471465B2
- example: Example 21, tables 9, 10 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.48
- f_number: 2.18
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
| 1 | 17.615 | 0.8 | 1.5251 / 56.3 | element 1 |
| 2 | 9.062 | 2.71 | air | asphere |
| 3 | 54.535 | 0.6 | 1.5251 / 56.3 | element 2 |
| 4 | 1.801 | 1.65 | air | asphere |
| 5 | -13.067 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.636 | 0.241 | air | asphere |
| 7 | 2.561 | 5.14 | 1.9068 / 21.2 | element 4 |
| 8 | 21.995 | 0.147 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 1.787 | 2.372 | 1.5891 / 61.2 | element 5, asphere |
| 11 | -0.834 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.48 | 6.441E-03 | -4.867E-06 | -2.993E-06 | 1.979E-08 |
| 4 | -3.3533 | 7.14E-03 | 4.873E-03 | 2.212E-04 | -9.288E-05 |
| 6 | -0.7037 | -1.643E-02 | -1.625E-03 | 1.488E-03 | -1.353E-04 |
| 10 | -2.9115 | -1.167E-02 | 7.251E-02 | -3.24E-02 | 0 |
| 11 | -2.6448 | -1.934E-02 | 2.737E-03 | 2.761E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.006 | printed | lens table of Example 21, tables 9, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
