# Small fisheye lens, 5 elements, 0.68 mm, f/2.2

- lens: US7471465B2/example-7
- source: US7471465B2
- example: Example 7, tables 3, 4 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.68
- f_number: 2.2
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
| 1 | 10.469 | 0.6 | 1.5251 / 56.3 | element 1 |
| 2 | 4.605 | 1.934 | air | asphere |
| 3 | -12.3 | 0.573 | 1.5251 / 56.3 | element 2 |
| 4 | 4.642 | 0.533 | air | asphere |
| 5 | -5.585 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.539 | 0.182 | air | asphere |
| 7 | 1.547 | 2.673 | 1.6073 / 26.6 | element 4, asphere |
| 8 | 2.794 | 0.05 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 0.952 | 2.293 | 1.5251 / 56.3 | element 5, asphere |
| 11 | -0.693 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.2373 | 9.468E-03 | -4.193E-05 | -2.262E-06 |
| 4 | 2.1156 | 2.767E-02 | 4.818E-03 | -1.72E-04 |
| 6 | -0.5661 | -4.924E-03 | -1.366E-02 | -1.204E-02 |
| 7 | 0.2531 | 4.05E-02 | -8.343E-03 | -2.707E-02 |
| 10 | -1.1197 | -7.753E-02 | 1.231E-02 | 3.965E-01 |
| 11 | -2.0218 | -2.403E-02 | 5.87E-02 | 2.138E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.68 | mm | 0.01 | printed | lens table of Example 7, tables 3, 4 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
