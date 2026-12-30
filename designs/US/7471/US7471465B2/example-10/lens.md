# Small fisheye lens, 5 elements, 0.48 mm, f/2.87

- lens: US7471465B2/example-10
- source: US7471465B2
- example: Example 10, tables 5, 6 and 11, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.48
- f_number: 2.87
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
| 1 | 16.734 | 0.8 | 1.5251 / 56.3 | element 1 |
| 2 | 7.308 | 2.638 | air | asphere |
| 3 | 81.463 | 0.6 | 1.5251 / 56.3 | element 2 |
| 4 | 1.434 | 1.537 | air | asphere |
| 5 | -17.839 | 0.7 | 1.5251 / 56.3 | element 3 |
| 6 | 1.414 | 0.409 | air | asphere |
| 7 | 2.162 | 4.05 | 1.8467 / 23.9 | element 4 |
| 8 | 4.902 | 0.1 | air |  |
| 9 | 0.973 | 1.57 | 1.5251 / 56.3 | stop, element 5, asphere |
| 10 | -0.985 | 0.558 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 | cover glass |
| 12 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -13.1716 | 5.92E-03 | -9.047E-06 | -2.882E-06 | 3.165E-09 |
| 4 | -2.0764 | 1.029E-02 | 1.173E-03 | 1.466E-04 | -9.197E-07 |
| 6 | -0.5703 | -3.261E-03 | -2.997E-03 | -3.647E-04 | 1.23E-04 |
| 9 | -0.8584 | -9.631E-02 | 5.708E-01 | -1.542E+00 | 0 |
| 10 | -1.8216 | 1.697E-01 | 4.693E-02 | 4.896E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.006 | printed | lens table of Example 10, tables 5, 6 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on surface 9: the text gives the distance from stop to lens as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
