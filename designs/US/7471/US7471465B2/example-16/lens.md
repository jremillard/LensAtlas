# Small fisheye lens, 5 elements, 0.48 mm, f/2.19

- lens: US7471465B2/example-16
- source: US7471465B2
- example: Example 16, tables 7, 8 and 11, in text.md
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
| 1 | 16.801 | 0.8 | 1.5251 / 56.3 | element 1 |
| 2 | 5.393 | 3.301 | air | asphere |
| 3 | 43.535 | 0.601 | 1.5251 / 56.3 | element 2 |
| 4 | 1.414 | 1.493 | air | asphere |
| 5 | -9.426 | 0.698 | 1.5251 / 56.3 | element 3 |
| 6 | 1.585 | 0.268 | air | asphere |
| 7 | 2.468 | 2.5 | 1.9068 / 21.2 | element 4 |
| 8 | 3.642 | 0.073 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 0.948 | 1.581 | 1.5891 / 61.2 | element 5, asphere |
| 11 | -1.179 | 0.687 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.8623 | 5.899E-03 | -7.473E-06 | -3.025E-06 | 7.785E-09 |
| 4 | -1.873 | 1.628E-02 | 2.574E-03 | 2.187E-04 | -3.271E-05 |
| 6 | -0.6373 | -1.003E-02 | -5.635E-03 | 3.955E-04 | -3.95E-04 |
| 10 | -0.9224 | -1.172E-01 | 5.039E-01 | -8.753E-01 | 0 |
| 11 | -1.9673 | 2.02E-01 | -1.685E-01 | 7.978E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.006 | printed | lens table of Example 16, tables 7, 8 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
