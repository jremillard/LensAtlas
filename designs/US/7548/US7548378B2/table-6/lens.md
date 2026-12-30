# Zoom projection lens, 15 elements, 15.87 to 30.67 mm, f/2.29 to 3.29

- lens: US7548378B2/table-6
- source: US7548378B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.87 to 30.67
- f_number: 2.29 to 3.29
- half_field_deg: 33.12 to 18.485
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.87 to 30.67 mm at f/2.29 to 3.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d10 | d14 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.87 | 2.29 | 33.12 | 1.41 | 4.82 | 26 | 34 | 0.496001 |
| 2 | 22.28 | 2.69 | 24.63 | 6.76 | 4.18 | 11.71 | 43.57 | 0.4964869 |
| 3 | 30.67 | 3.29 | 18.485 | 4.21 | 3.55 | 0.79 | 57.68 | 0.4860534 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.115 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 112.458 | 2 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 14.579 | 5.91 | air |  |
| 5 | -23.369 | 1.5 | 1.834 / 37.35 | element 3 |
| 6 | 59.812 | 6.16 | 1.53172 / 48.84 | element 4 |
| 7 | -12.5 | 1.5 | 1.8042 / 46.49 | element 5 |
| 8 | -29.515 | 0.2 | air |  |
| 9 | -809.806 | 2.62 | 1.80518 / 25.46 | element 6 |
| 10 | -36.139 | d10 | air |  |
| 11 | -15.687 | 1.4 | 1.8042 / 46.49 | element 7 |
| 12 | -22.903 | 0.2 | air |  |
| 13 | 1422.517 | 1.98 | 1.7495 / 35.04 | element 8 |
| 14 | -75.841 | d14 | air |  |
| 15 | 311.435 | 2.62 | 1.497 / 81.61 | element 9 |
| 16 | -91.626 | 0.2 | air |  |
| 17 | 22.113 | 6 | 1.48749 / 70.45 | element 10 |
| 18 | -152.717 | 8.52 | air |  |
| 19 | -46.003 | 2 | 1.694 / 56.3 | element 11 |
| 20 | -78.165 | 2.95 | air | asphere |
| 21 | -77.844 | 3.2 | 1.8061 / 33.27 | element 12 |
| 22 | 21.782 | 7.8 | 1.497 / 81.61 | element 13 |
| 23 | -30.117 | 0.2 | air |  |
| 24 | -88.769 | 3.5 | 1.62299 / 58.11 | element 14 |
| 25 | -31.122 | d25 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 27 | -44 | 0.66 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.3026536 | 4.46478E-05 | -1.45766E-07 | 1.72279E-09 | -1.05638E-11 | 3.28893E-14 |
| 20 | 0 | 2.57826E-05 | -4.19184E-09 | -2.80074E-11 | 9.94301E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.87 | mm | 0.0635 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 22.28 | mm | 0.0891 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 30.67 | mm | 0.123 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names surface 431 (row 21) for the second set of aspheric terms. Traced there, the
  picture is not sharp anywhere. On surface 422 (row 20), the aspheric surface of the sister tables,
  it is sharp to about 0.02 mm over the whole field at all positions, so the terms are listed there.
- Surface 15 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
