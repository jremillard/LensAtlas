# Zoom projection lens, 15 elements, 15.9 to 30.85 mm, f/2.29 to 3.09

- lens: US7394599B2/table-2
- source: US7394599B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.9 to 30.85
- f_number: 2.29 to 3.09
- half_field_deg: 33.04 to 18.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is 15.9
to 30.85 mm at f/2.29 to 3.09. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.9 | 2.29 | 33.04 | 1.03 | 25.79 | 34 | 0.4928515 |
| 2 | 23.89 | 2.68 | 23.135 | 5.06 | 9.41 | 46.37 | 0.5251039 |
| 3 | 30.85 | 3.09 | 18.41 | 1.04 | 1.07 | 58.73 | 0.5108317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.552 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -274.865 | d2 | air |  |
| 3 | 96.322 | 2 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 14.175 | 5.46 | air |  |
| 5 | -34.467 | 3.93 | 1.8042 / 46.49 | element 3 |
| 6 | 35.359 | 4.27 | 1.68893 / 31.16 | element 4 |
| 7 | -32.193 | 2.17 | air |  |
| 8 | -13.144 | 2.64 | 1.72916 / 54.66 | element 5 |
| 9 | -24.544 | 0.2 | air |  |
| 10 | 139.174 | 4 | 1.717 / 47.99 | element 6 |
| 11 | -28.178 | 0.69 | air |  |
| 12 | -22.137 | 2 | 1.713 / 53.93 | element 7 |
| 13 | -43.085 | d13 | air |  |
| 14 | 27.897 | 5.42 | 1.497 / 81.61 | element 8 |
| 15 | -83.253 | 0.2 | air |  |
| 16 | 35.835 | 2.73 | 1.48749 / 70.45 | element 9 |
| 17 | 89.125 | 8.18 | air |  |
| 18 | -28.974 | 1 | 1.834 / 37.35 | element 10 |
| 19 | 23.145 | 4.63 | 1.60602 / 57.44 | element 11 |
| 20 | -132.559 | 0.21 | air | asphere |
| 21 | 47.686 | 5.38 | 1.7495 / 35.04 | element 12 |
| 22 | -32.093 | 1.01 | air |  |
| 23 | -137.752 | 1.2 | 1.834 / 37.35 | element 13 |
| 24 | 21.78 | 8.46 | 1.48749 / 70.45 | element 14 |
| 25 | -27.807 | d25 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -135.779 | 5.91115E-05 | -2.04333E-07 | 1.52117E-09 | -7.14489E-12 | 2.12959E-14 |
| 20 | -29.2739 | 2.37252E-05 | 5.23166E-09 | -6.51162E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.9 | mm | 0.0636 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 23.89 | mm | 0.0956 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 17 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
