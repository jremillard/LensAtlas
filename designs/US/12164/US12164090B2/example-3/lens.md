# Wide-angle camera lens, 6 elements, 5.077 mm, f/1.587

- lens: US12164090B2/example-3
- source: US12164090B2
- example: Example 3, in text.md
- type: wide-angle camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.077
- f_number: 1.587
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Tamron Co., Ltd. from the patent "Imaging apparatus and moving body". It
has 6 elements and four aspheric surfaces. The focal length is 5.077 mm at f/1.587, with a half
field of 60 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d13 | focal length |
|---|---|---|---|---|
| 1 | infinity | 1.737 | 1.536 | 5.077 |
| 2 | 5000 | 1.73 | 1.543 | not given |
| 3 | 2000 | 1.719 | 1.554 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7395 | 1 | 1.84819 / 39.96 | element 1, asphere |
| 2 | 2.6436 | 1.817 | air | asphere |
| 3 | -11.5121 | 5.031 | 1.77829 / 23.91 | element 2 |
| 4 | -9.9198 | 0 | air |  |
| 5 | infinity | 1.893 | air | stop |
| 6 | 14.4595 | 3.48 | 1.6188 / 63.85 | element 3, asphere |
| 7 | -7.4589 | 0.25 | air | asphere |
| 8 | 11.7828 | 2.522 | 1.618 / 63.4 | element 4 |
| 9 | -11.9307 | 0.01 | 1.56732 / 42.84 | cement layer |
| 10 | -11.9307 | 0.626 | 1.8545 / 25.15 | element 5 |
| 11 | 9.1892 | d11 | air |  |
| 12 | 8.4295 | 2.542 | 1.618 / 63.4 | element 6 |
| 13 | -1061.5265 | d13 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 | plate |
| 15 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.29952 | -5.32894E-03 | 1.92822E-04 | -2.51105E-06 | -3.67698E-08 |
| 2 | -1.69223 | -1.23061E-03 | 2.50316E-04 | -6.12977E-06 | 7.7049E-07 |
| 6 | 0 | -1.42697E-04 | -2.52694E-08 | 2.15506E-07 | 1.3507E-10 |
| 7 | 0.00068 | 3.27942E-04 | 2.32251E-06 | 2.18147E-07 | 1.59564E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.077 | mm | 0.0203 | printed | tables 12 to 15 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 2.000 mm for the last distance. The printed back focus in air (4.866 mm) and the
  total length (25.943 mm) both ask for 1 mm more, and so does the paraxial focus. A row with 1.000
  mm seems to be lost, so the last distance is 3 mm here.
- Aspheric terms: the row for A8 has the label A6 in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
