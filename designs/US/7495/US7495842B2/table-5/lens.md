# Zoom projection lens, 13 elements, 15.89 to 30.7 mm, f/2.29 to 3.28

- lens: US7495842B2/table-5
- source: US7495842B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.89 to 30.7
- f_number: 2.29 to 3.28
- half_field_deg: 33.02 to 18.255
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.89 to 30.7 mm at f/2.29 to 3.28. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 15.89 | 2.29 | 33.02 | 1.63 | 23.77 | 34.01 | 0.4894601 |
| 2 | 23.88 | 2.79 | 22.96 | 4.99 | 8.59 | 45.83 | 0.4880798 |
| 3 | 30.7 | 3.28 | 18.255 | 1.02 | 1.05 | 57.33 | 0.4968488 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 246.129 | 2.44 | 1.5168 / 64.2 | element 1 |
| 2 | -202.205 | d2 | air |  |
| 3 | 58.275 | 2.01 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.052 | 5.12 | air |  |
| 5 | -45.823 | 2.31 | 1.8042 / 46.49 | element 3 |
| 6 | 51.408 | 11.06 | 1.75211 / 25.05 | element 4 |
| 7 | -44.515 | 1.79 | air |  |
| 8 | -15.921 | 3.22 | 1.8042 / 46.49 | element 5 |
| 9 | -35.476 | 0.25 | air |  |
| 10 | 289.65 | 3 | 1.60342 / 38 | element 6 |
| 11 | -50.668 | d11 | air |  |
| 12 | 20.681 | 6 | 1.48749 / 70.45 | element 7 |
| 13 | -150.679 | 0.23 | air |  |
| 14 | 36.631 | 3.92 | 1.497 / 81.61 | element 8 |
| 15 | -112.554 | 2.06 | air |  |
| 16 | -50.572 | 1.2 | 1.7995 / 42.35 | element 9 |
| 17 | 32.212 | 3.11 | 1.5425 / 62.9 | element 10 |
| 18 | -313.756 | 4.81 | air | asphere |
| 19 | -124.163 | 1.36 | 1.7859 / 43.93 | element 11 |
| 20 | 26.121 | 5.98 | 1.48749 / 70.45 | element 12 |
| 21 | -32.159 | 0.2 | air |  |
| 22 | -354.8 | 4.1 | 1.497 / 81.61 | element 13 |
| 23 | -29.207 | d23 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -22.3499 | 3.75794E-05 | -9.27548E-08 | 5.35782E-10 | -1.97311E-12 | 4.00087E-15 |
| 18 | -46.3244 | 4.65016E-05 | 2.39299E-08 | 2.66882E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.89 | mm | 0.0636 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 23.88 | mm | 0.0955 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.7 | mm | 0.123 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
