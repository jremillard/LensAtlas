# Small wide-angle lens, 3 elements, 1.04 mm, f/3.25

- lens: US7471465B2/example-19
- source: US7471465B2
- example: Example 19, tables 9, 10 and 11, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 3.25
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A small wide-angle lens by Alps Electric from the patent "Optical apparatus", for cameras in cars
and for surveillance. It has 3 elements and sees 90 degrees horizontally.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.683 | 0.7 | 1.5251 / 56.3 | element 1, asphere |
| 2 | 0.793 | 0.814 | air | asphere |
| 3 | 1.329 | 1.63 | 1.6073 / 26.6 | element 2, asphere |
| 4 | 1.652 | 0.668 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 1.46 | 2.347 | 1.5251 / 56.3 | element 3, asphere |
| 7 | -0.716 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 9 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.53E-02 | -9.938E-04 | 1.68E-03 | -2.128E-04 |
| 2 | -0.7479 | 2.893E-01 | -2.182E-01 | -2.124E-02 | 1.118E-02 |
| 3 | -0.0703 | 2.037E-01 | -2.505E-01 | 2.143E-01 | -8.986E-02 |
| 6 | 0.6717 | -7.013E-02 | 6.535E-02 | -1.073E-01 | 0 |
| 7 | -2.0091 | -8.487E-03 | 6.794E-02 | -2.812E-02 | 6.274E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.01 | printed | lens table of Example 19, tables 9, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
