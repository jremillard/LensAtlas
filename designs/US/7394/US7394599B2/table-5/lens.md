# Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.11

- lens: US7394599B2/table-5
- source: US7394599B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.85
- f_number: 2.29 to 3.11
- half_field_deg: 33.03 to 18.405
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.85 mm at f/2.29 to 3.11. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d12 | d24 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.03 | 1.04 | 25.84 | 34 | 0.4802838 |
| 2 | 23.9 | 2.7 | 23.125 | 5.07 | 9.41 | 46.41 | 0.5017852 |
| 3 | 30.85 | 3.11 | 18.405 | 1.04 | 1.07 | 58.78 | 0.4656918 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.942 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -260.15 | d2 | air |  |
| 3 | 74.34 | 2.05 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 13.713 | 6.28 | air |  |
| 5 | -25.573 | 1.8 | 1.58913 / 61.25 | element 3 |
| 6 | 60.291 | 4.15 | 1.7552 / 27.52 | element 4 |
| 7 | -35.037 | 2.2 | air |  |
| 8 | -12.763 | 3.8 | 1.8061 / 33.27 | element 5 |
| 9 | -23.458 | 0.2 | air |  |
| 10 | 174.427 | 5.18 | 1.70154 / 41.15 | element 6 |
| 11 | -17.641 | 1.8 | 1.8042 / 46.49 | element 7 |
| 12 | -56.152 | d12 | air |  |
| 13 | 25.047 | 5.91 | 1.497 / 81.61 | element 8 |
| 14 | -84.177 | 0.2 | air |  |
| 15 | 38.621 | 2.5 | 1.497 / 81.61 | element 9 |
| 16 | 72.814 | 7.5 | air |  |
| 17 | -29.912 | 1.01 | 1.7725 / 49.65 | element 10 |
| 18 | 24.376 | 4.55 | 1.60602 / 57.44 | element 11 |
| 19 | -99.864 | 0.2 | air | asphere |
| 20 | 36.053 | 6.22 | 1.48749 / 70.45 | element 12 |
| 21 | -26.799 | 0.2 | air |  |
| 22 | -104.655 | 1.2 | 1.7859 / 43.93 | element 13 |
| 23 | 21.559 | 8.23 | 1.48749 / 70.45 | element 14 |
| 24 | -27.531 | d24 | air |  |
| 25 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 26 | -44 | 0.63 | air |  |
| 27 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -79.6562 | 6.48558E-05 | -2.60113E-07 | 2.19632E-09 | -1.14247E-11 | 3.39302E-14 |
| 19 | -52.4383 | 2.49838E-05 | 3.99391E-08 | -6.17801E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 23.9 | mm | 0.0956 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
