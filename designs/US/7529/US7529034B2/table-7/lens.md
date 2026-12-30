# Zoom projection lens, 14 elements, 15.91 to 30.78 mm, f/2.29 to 3.27

- lens: US7529034B2/table-7
- source: US7529034B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.78
- f_number: 2.29 to 3.27
- half_field_deg: 33.04 to 18.465
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 14 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.78 mm at f/2.29 to 3.27. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d13 | d24 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.04 | 6.41 | 24.73 | 34 | 0.4004116 |
| 2 | 22.05 | 2.68 | 25.075 | 4.44 | 11.15 | 43.79 | 0.3172463 |
| 3 | 30.78 | 3.27 | 18.465 | 3.35 | 0.79 | 57.77 | 0.1286258 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.459 | 2 | 1.8061 / 40.88 | element 1, asphere |
| 2 | 14.751 | 5.85 | air |  |
| 3 | -23.9 | 1.4 | 1.84666 / 23.78 | element 2 |
| 4 | 34.61 | 5.44 | 1.72825 / 28.32 | element 3 |
| 5 | -17.855 | 0.88 | air |  |
| 6 | -15.437 | 1.46 | 1.8042 / 46.49 | element 4 |
| 7 | -44.323 | 0.2 | air |  |
| 8 | infinity | 2.6 | 1.84666 / 23.78 | element 5 |
| 9 | -37.03 | d9 | air |  |
| 10 | -15.711 | 1.4 | 1.8042 / 46.49 | element 6 |
| 11 | -23.734 | 0.2 | air |  |
| 12 | infinity | 2.03 | 1.72342 / 37.99 | element 7 |
| 13 | -64.695 | d13 | air |  |
| 14 | 32.763 | 4.95 | 1.497 / 81.61 | element 8 |
| 15 | -67.053 | 0.2 | air |  |
| 16 | 69.008 | 2.5 | 1.48749 / 70.45 | element 9 |
| 17 | -563.104 | 8.51 | air |  |
| 18 | -27.396 | 4.2 | 1.8061 / 40.4 | element 10 |
| 19 | -61.583 | 5.15 | air | asphere |
| 20 | -348.537 | 3.71 | 1.5168 / 64.2 | element 11 |
| 21 | -26.991 | 0.2 | air |  |
| 22 | 123.928 | 1.4 | 1.834 / 37.35 | element 12 |
| 23 | 20.896 | 6.89 | 1.4565 / 90.22 | element 13 |
| 24 | -36.431 | d24 | air |  |
| 25 | -100 | 3 | 1.7725 / 49.6 | element 14 |
| 26 | -44 | 0.66 | air |  |
| 27 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.11826 | 4.26516E-05 | -9.49208E-08 | 1.42583E-09 | -9.15188E-12 | 3.1822E-14 |
| 19 | 10.047 | 2.01054E-05 | 3.68014E-09 | 2.088E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 22.05 | mm | 0.0882 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 30.78 | mm | 0.123 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the screen at the printed 1700 mm the image moves by 0.27 mm over the zoom range, more than
  in the other tables of the patent. The focal lengths agree.
- Surface 17 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
