# Small very wide-angle lens, 4 elements, 0.82 mm, f/2.84

- lens: US7471465B2/example-20
- source: US7471465B2
- example: Example 20, tables 9, 10 and 11, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.82
- f_number: 2.84
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: AI

## Description

A small very wide-angle lens by Alps Electric from the patent "Optical apparatus", for cameras in
cars and for surveillance. It has 4 elements and sees 130 degrees horizontally.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.31 | 0.7 | 1.5251 / 56.3 | element 1, asphere |
| 2 | 4.048 | 2.055 | air |  |
| 3 | -8.022 | 0.7 | 1.5251 / 56.3 | element 2 |
| 4 | 1.274 | 0.595 | air | asphere |
| 5 | 2.075 | 4.457 | 1.6073 / 26.6 | element 3, asphere |
| 6 | 2.898 | 0.202 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 1.402 | 2.424 | 1.5251 / 56.3 | element 4, asphere |
| 9 | -0.875 | 0.809 | air | asphere |
| 10 | infinity | 0.3 | 1.5891 / 61.2 | cover glass |
| 11 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.105E-03 | 1.962E-04 | 1.277E-06 | -1.423E-07 |
| 4 | -1.1252 | 2.963E-02 | -4.267E-03 | -4.11E-04 | 0 |
| 5 | -0.175 | 3.929E-02 | -8.948E-03 | -3.234E-05 | 0 |
| 8 | -1.8886 | 3.033E-02 | 3.322E-03 | -1.605E-02 | 9.577E-03 |
| 9 | -3.4541 | -1.654E-01 | 1.743E-01 | -2.653E-02 | 2.574E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.82 | mm | 0.01 | printed | lens table of Example 20, tables 9, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
