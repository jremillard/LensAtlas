# Zoom projection lens, 13 elements, 15.91 to 30.85 mm, f/2.29 to 3.4

- lens: US7394599B2/table-7
- source: US7394599B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.85
- f_number: 2.29 to 3.4
- half_field_deg: 33.03 to 18.385
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 3 aspheric surfaces. The focal length is
15.91 to 30.85 mm at f/2.29 to 3.4. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d9 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.03 | 1.04 | 25.4 | 34 | 0.4949159 |
| 2 | 23.91 | 2.69 | 23.11 | 4.95 | 9.19 | 46.3 | 0.4846634 |
| 3 | 30.85 | 3.4 | 18.385 | 1.04 | 1.07 | 58.32 | 0.4714431 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.425 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -400 | d2 | air |  |
| 3 | 30.356 | 2 | 1.8042 / 46.49 | element 2, asphere |
| 4 | 11.614 | 6.22 | air |  |
| 5 | -29.103 | 4.01 | 1.717 / 47.99 | element 3 |
| 6 | 90.272 | 7.16 | 1.84666 / 23.78 | element 4 |
| 7 | -25.517 | 1.3 | air |  |
| 8 | -14.375 | 8.41 | 1.80486 / 24.74 | element 5 |
| 9 | -29.753 | d9 | air | asphere |
| 10 | 27.399 | 4.92 | 1.497 / 81.61 | element 6 |
| 11 | -208.679 | 0.2 | air |  |
| 12 | 44.904 | 3.43 | 1.497 / 81.61 | element 7 |
| 13 | -399.439 | 7.21 | air |  |
| 14 | -32.961 | 1 | 1.8042 / 46.49 | element 8 |
| 15 | 26.732 | 4.06 | 1.57135 / 52.95 | element 9 |
| 16 | -175.346 | 0.2 | air | asphere |
| 17 | 37.737 | 6.06 | 1.48749 / 70.45 | element 10 |
| 18 | -27.03 | 0.2 | air |  |
| 19 | -399.943 | 1.2 | 1.8042 / 46.49 | element 11 |
| 20 | 22.482 | 8.67 | 1.48749 / 70.45 | element 12 |
| 21 | -29.72 | d21 | air |  |
| 22 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -4.49852 | 4.5561E-05 | -5.90755E-08 | 9.8661E-10 | -6.47252E-12 | 2.53858E-14 |
| 9 | 0 | -7.62091E-06 | -1.49971E-08 | 3.40757E-11 | -2.43114E-13 | 0 |
| 16 | 110.025 | 3.28995E-05 | 1.57008E-08 | -1.83013E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 23.91 | mm | 0.0956 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
