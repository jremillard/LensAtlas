# Wide-angle lens, 8 elements, 1.693 mm, f/2

- lens: US10203487B2/example-5
- source: US10203487B2
- example: Example 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.693
- f_number: 2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Seiko Epson from the patent "Imaging lens system, imaging apparatus and
projector". It has 8 elements with 4 aspheric surfaces. The focal length is 1.693 mm at f/2, with a
half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.612 | 1 | 1.816 / 46.62 |  |
| 2 | 6.863 | 2.81 | air |  |
| 3 | 14.662 | 0.9 | 1.816 / 46.62 |  |
| 4 | 4.664 | 3.057 | air |  |
| 5 | -24.071 | 0.8 | 1.8061 / 40.93 |  |
| 6 | 7.109 | 0.917 | air |  |
| 7 | 26.046 | 3 | 1.92286 / 20.88 | asphere |
| 8 | -8.393 | 4.874 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 10.41 | 1 | 1.58913 / 61.13 |  |
| 11 | -6.396 | 0.771 | air |  |
| 12 | -5.002 | 0.7 | 1.84666 / 23.78 |  |
| 13 | 4.527 | 1.771 | 1.62041 / 60.29 |  |
| 14 | -60.009 | 0.1 | air |  |
| 15 | 8 | 3.2 | 1.6968 / 55.46 | asphere |
| 16 | -4.236 | 1 | air | asphere |
| 17 | infinity | 1.8 | 1.51633 / 64.14 | plane plate |
| 18 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 7.5025E-04 | -1.2247E-05 | 0 | 0 |
| 8 | 1.4859 | 6.8766E-04 | -8.8345E-07 | 0 | 0 |
| 15 | 0.3253 | -2.393E-03 | 4.826E-05 | 0 | 0 |
| 16 | 0 | 1.9477E-03 | 8.042E-05 | -8.9E-06 | 6.4376E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.693 | mm | 0.00677 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
