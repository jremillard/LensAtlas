# Small fisheye lens, 5 elements, 0.49 mm, f/2.9

- lens: US7471465B2/example-17
- source: US7471465B2
- example: Example 17, tables 7, 8 and 11, in text.md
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
| 1 | 13.247 | 0.7 | 1.5251 / 56.3 | element 1 |
| 2 | 4.175 | 2.505 | air | asphere |
| 3 | -198.488 | 0.5 | 1.5251 / 56.3 | element 2 |
| 4 | 3.255 | 1.106 | air | asphere |
| 5 | -23.213 | 0.6 | 1.5251 / 56.3 | element 3 |
| 6 | 1.556 | 0.61 | air | asphere |
| 7 | 2.506 | 5.288 | 1.6073 / 26.6 | element 4, asphere |
| 8 | 2.898 | 0.05 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 0.894 | 1.93 | 1.5251 / 56.3 | element 5, asphere |
| 11 | -1.095 | 0.609 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.5263 | 6.589E-03 | -7.344E-06 | -2.67E-06 |
| 4 | -1.1182 | -6.208E-05 | 2.085E-03 | 4.408E-04 |
| 6 | -0.3514 | 6.067E-03 | -6.624E-03 | -2.912E-03 |
| 7 | 0.6235 | 1.863E-02 | 8.991E-04 | -2.315E-03 |
| 10 | -1.1895 | -3.684E-02 | 6.295E-01 | -2.398E+00 |
| 11 | -1.7533 | 2.755E-01 | -2.455E-01 | 9.175E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.49 | mm | 0.006 | printed | lens table of Example 17, tables 7, 8 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
