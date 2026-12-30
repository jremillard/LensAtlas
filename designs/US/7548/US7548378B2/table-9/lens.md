# Zoom projection lens, 14 elements, 15.91 to 30.79 mm, f/2.29 to 3.23

- lens: US7548378B2/table-9
- source: US7548378B2
- example: Table 9 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.79
- f_number: 2.29 to 3.23
- half_field_deg: 33.05 to 18.395
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.79 mm at f/2.29 to 3.23. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.05 | 1.27 | 5.66 | 24.94 | 34 | 0.4885068 |
| 2 | 22.21 | 2.66 | 24.65 | 6.67 | 4.12 | 11.69 | 43.38 | 0.4959104 |
| 3 | 30.79 | 3.23 | 18.395 | 4.16 | 3.25 | 0.79 | 57.66 | 0.49869 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.782 | 2.2 | 1.56732 / 42.84 | element 1 |
| 2 | -400 | d2 | air |  |
| 3 | 80.203 | 2.01 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 14.206 | 5.84 | air |  |
| 5 | -26.713 | 1.4 | 1.8042 / 46.49 | element 3 |
| 6 | 34.704 | 5.41 | 1.61293 / 36.96 | element 4 |
| 7 | -16.467 | 0.94 | air |  |
| 8 | -13.629 | 1.4 | 1.8061 / 40.73 | element 5 |
| 9 | -41.297 | 0.2 | air |  |
| 10 | infinity | 2.64 | 1.80518 / 25.46 | element 6 |
| 11 | -35.68 | d11 | air |  |
| 12 | -16.491 | 1.4 | 1.64769 / 33.84 | element 7 |
| 13 | -22.543 | 0.2 | air |  |
| 14 | infinity | 2.37 | 1.497 / 81.61 | element 8 |
| 15 | -48.818 | d15 | air |  |
| 16 | 28.103 | 5.56 | 1.497 / 81.61 | element 9 |
| 17 | -49.743 | 8.03 | air |  |
| 18 | -30.999 | 2 | 1.80486 / 24.74 | element 10 |
| 19 | -49.216 | 10.25 | air | asphere |
| 20 | -152.256 | 3.26 | 1.72825 / 28.32 | element 11 |
| 21 | -29.833 | 0.3 | air |  |
| 22 | 400 | 1.2 | 1.8061 / 33.27 | element 12 |
| 23 | 19.267 | 6.61 | 1.497 / 81.61 | element 13 |
| 24 | -52.081 | d24 | air |  |
| 25 | -100 | 3 | 1.7725 / 49.6 | element 14 |
| 26 | -44 | 0.66 | air |  |
| 27 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.132458 | 3.73134E-05 | -1.14153E-07 | 1.36157E-09 | -8.4555E-12 | 2.77244E-14 |
| 19 | 0 | 1.86235E-05 | 1.31128E-08 | -5.77849E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 30.79 | mm | 0.123 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Row 19 (surface 422): the patent prints the aspheric terms with the opposite signs, A4 =
  -1.86235E-05, A6 = -1.31128E-08, A8 = 5.77849E-13. With these the picture is not sharp anywhere.
  With all three signs turned it is sharp to about 0.015 mm over the whole field at all positions.
- Surface 17 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
