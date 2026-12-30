# Portrait lens, 8 elements, 87.3 mm, f/1.34, diffractive

- lens: US8194319B2/example-3
- source: US8194319B2
- example: Third Numerical Example, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.3
- f_number: 1.34
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A portrait lens by Canon from the patent "Optical system and optical apparatus including the same".
A layer of resin filled with tiny particles of titanium oxide (index 1.70877, Abbe number 21.6) and
a diffractive face together correct the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.3337 | 7.29 | 1.69680 / 55.53 | element 1 |
| 2 | 588.1013 | 0.15 | air |  |
| 3 | 62.09 | 10.39 | 1.83481 / 42.72 | element 2 |
| 4 | 65.8867 | 0.15 | air |  |
| 5 | 55.1449 | 18.95 | 1.83400 / 37.16 | element 3, asphere |
| 6 | 129.307 | 1.77 | 1.70877 / 21.63 | resin layer |
| 7 | 1455.6152 | 3.74 | 1.84666 / 23.94 | element 5, diffractive |
| 8 | 27.1909 | 12.21 | air |  |
| 9 | infinity | 9.15 | air | stop |
| 10 | -28.8458 | 4.23 | 1.72151 / 29.23 | element 6 |
| 11 | 100.246 | 9.38 | 1.83481 / 42.72 | element 7 |
| 12 | -43.5749 | 0.15 | air |  |
| 13 | 201.9952 | 4.17 | 1.83400 / 37.16 | element 8 |
| 14 | -92.9218 | 1.6 | air |  |
| 15 | 140.4962 | 2.7 | 1.48749 / 70.24 | element 9 |
| 16 | 2782.9796 | 39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.70955E-07 | -8.93743E-12 | -1.17124E-13 | 4.51467E-17 |

| surface | C2 |
|---|---|
| 7 | -1.72219E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.3 | mm | 0.349 | printed | lens table of Third Numerical Example in text.md |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.1 | printed | lens table of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase term C1 of the patent is C2 here. It counts as an added optical path in mm.
- The space behind the stop, surface 9, is printed as 0.00. With it the focal length is 81.7 mm, the
  back focus 40.5 mm and the lens is not sharp. The 9.15 mm used here are calculated: the printed
  87.3 mm and 39.00 mm follow both.
- In the row of the stop the patent prints 35.1250 in the column of the radii. That is probably its
  diameter; the stop is flat here.
- The table was read by an AI from the text of the patent and traced before it was taken.
