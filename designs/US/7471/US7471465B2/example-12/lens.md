# Small fisheye lens, 5 elements, 0.8 mm, f/2.88

- lens: US7471465B2/example-12
- source: US7471465B2
- example: Example 12, tables 5, 6 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 2.88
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
| 1 | 20.273 | 1.2 | 1.6031 / 60.6 | element 1 |
| 2 | 8.789 | 3.76 | air |  |
| 3 | 37.036 | 0.95 | 1.5251 / 56.3 | element 2, asphere |
| 4 | 6.341 | 2.793 | air | asphere |
| 5 | -11.579 | 0.907 | 1.5251 / 56.3 | element 3, asphere |
| 6 | 1.676 | 1.08 | air | asphere |
| 7 | 3.929 | 7 | 1.8467 / 23.8 | element 4 |
| 8 | 2.62 | 0.1 | air |  |
| 9 | 1.217 | 2.426 | 1.5163 / 64.1 | stop, element 5, asphere |
| 10 | -1.343 | 0.847 | air | asphere |
| 11 | infinity | 0.5 | 1.5163 / 64.1 | cover glass |
| 12 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.006E-05 | -9.094E-07 | -1.45E-08 | 4.52E-10 |
| 4 | 0.0909 | 2.87E-03 | -7.51E-06 | 7.866E-06 | -7.428E-07 |
| 5 | 0 | -6.668E-04 | 1.684E-05 | 1.689E-06 | -7.958E-08 |
| 6 | -2.1245 | 1.453E-03 | 5.065E-04 | -6.029E-06 | -6.009E-06 |
| 9 | 1.1573 | -1.79E-01 | -1.381E-01 | -7.804E-02 | 0 |
| 10 | -0.8995 | 4.363E-02 | 9.781E-03 | 1.891E-03 | 1.721E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.01 | printed | lens table of Example 12, tables 5, 6 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 10 is printed as 0.8995. With it the light is spread over 100 µm and
  more, with -0.8995 over 7 µm. The minus sign is added here.
- A8 of surface 6 is printed as -6.029E-05. With it the edge of the picture is spread over 15 µm,
  with -6.029E-06 over 2 µm. The smaller value is used here.
- The stop lies on surface 9: the text gives the distance from stop to lens as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
