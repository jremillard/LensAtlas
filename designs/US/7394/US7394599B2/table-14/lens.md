# Zoom projection lens, 13 elements, 15.91 to 30.86 mm, f/2.29 to 3.3

- lens: US7394599B2/table-14
- source: US7394599B2
- example: Table 14 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.86
- f_number: 2.29 to 3.3
- half_field_deg: 33.02 to 18.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.86 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 33.02 | 1.32 | 25.6 | 34.03 | 0.4980308 |
| 2 | 23.92 | 2.8 | 23.15 | 5.13 | 9.23 | 46.6 | 0.4913168 |
| 3 | 30.86 | 3.3 | 18.42 | 1.06 | 1.07 | 58.83 | 0.4887583 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.403 | 2.5 | 1.48749 / 70.45 | element 1 |
| 2 | -276.62 | d2 | air |  |
| 3 | 72.176 | 2 | 1.81474 / 37.03 | element 2, asphere |
| 4 | 13.62 | 5.07 | air |  |
| 5 | -62.119 | 1.83 | 1.7859 / 43.93 | element 3 |
| 6 | 24.295 | 4.85 | 1.78472 / 25.72 | element 4 |
| 7 | -45.651 | 3.92 | air |  |
| 8 | -14.095 | 4.88 | 1.8042 / 46.49 | element 5 |
| 9 | -32.213 | 0.2 | air |  |
| 10 | 412.742 | 2.69 | 1.8042 / 46.49 | element 6 |
| 11 | -59.136 | d11 | air |  |
| 12 | 26.966 | 5.71 | 1.497 / 81.61 | element 7 |
| 13 | -57.924 | 8.64 | air |  |
| 14 | -24.335 | 1.01 | 1.7433 / 49.23 | element 8 |
| 15 | 38.108 | 3.75 | 1.6097 / 57.8 | element 9 |
| 16 | -76.282 | 0.2 | air | asphere |
| 17 | 43.109 | 7.76 | 1.497 / 81.61 | element 10 |
| 18 | -22.646 | 4.1 | air |  |
| 19 | 499.661 | 1.21 | 1.8042 / 46.49 | element 11 |
| 20 | 20.561 | 7.91 | 1.48749 / 70.45 | element 12 |
| 21 | -37.626 | d21 | air |  |
| 22 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -28.2344 | 4.1553E-05 | -7.75455E-08 | 2.93961E-10 | -1.58232E-13 | -3.18804E-16 |
| 16 | -49.9934 | 1.55112E-05 | 7.76853E-08 | -9.69929E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 14 in text.md |
| f_2 | focal length | position 2 | 23.92 | mm | 0.0957 | printed | Table 14 in text.md |
| f_3 | focal length | position 3 | 30.86 | mm | 0.123 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
