# Small wide-angle lens, 4 elements, 1.04 mm, f/2.45

- lens: US7471465B2/example-1
- source: US7471465B2
- example: Example 1, tables 1, 2 and 11, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 2.45
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A small wide-angle lens by Alps Electric from the patent "Optical apparatus", for cameras in cars
and for surveillance. It has 4 elements and sees 90 degrees horizontally.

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
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.883 | 0.7 | 1.5425 / 62.9 | element 1 |
| 2 | 5.449 | 0.985 | air |  |
| 3 | -9.936 | 0.7 | 1.5251 / 56.3 | element 2 |
| 4 | 1.302 | 0.44 | air | asphere |
| 5 | 2.387 | 4.5 | 1.6073 / 26.6 | element 3, asphere |
| 6 | 2.234 | 0.1 | air |  |
| 7 | 1.096 | 2.44 | 1.5425 / 62.9 | stop, element 4, asphere |
| 8 | -1.318 | 1.287 | air | asphere |
| 9 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 10 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.9375 | -3.64E-03 | -8.344E-04 | -1.3E-03 | 8.247E-05 |
| 5 | -0.0297 | 1.222E-02 | -1.196E-03 | -7.928E-04 | -4.011E-05 |
| 7 | -2.3978 | 7.676E-02 | 6.389E-02 | -4.182E-01 | 6.756E-01 |
| 8 | -1.3704 | 5.763E-02 | 1.552E-02 | 1.726E-02 | 2.943E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.01 | printed | lens table of Example 1, tables 1, 2 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on surface 7: the text gives the distance from stop to lens as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
