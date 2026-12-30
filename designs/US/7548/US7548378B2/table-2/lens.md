# Zoom projection lens, 15 elements, 15.88 to 30.74 mm, f/2.29 to 3.22

- lens: US7548378B2/table-2
- source: US7548378B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.88 to 30.74
- f_number: 2.29 to 3.22
- half_field_deg: 33.08 to 18.445
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.88 to 30.74 mm at f/2.29 to 3.22. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.88 | 2.29 | 33.08 | 1.37 | 5.28 | 24.83 | 34 | 0.5072711 |
| 2 | 22.08 | 2.65 | 24.84 | 6.54 | 4.26 | 11.72 | 42.95 | 0.5203119 |
| 3 | 30.74 | 3.22 | 18.445 | 4.02 | 3.58 | 0.79 | 57.09 | 0.5132538 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.726 | 2.22 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 148.237 | 2 | 1.8061 / 40.71 | element 2, asphere |
| 4 | 15.622 | 5.41 | air |  |
| 5 | -28.28 | 1.5 | 1.834 / 37.35 | element 3 |
| 6 | 28.142 | 4.99 | 1.6727 / 32.17 | element 4 |
| 7 | -21.104 | 1.24 | air |  |
| 8 | -14.635 | 1.95 | 1.834 / 37.35 | element 5 |
| 9 | -30.07 | 0.2 | air |  |
| 10 | -578.19 | 2.52 | 1.78472 / 25.72 | element 6 |
| 11 | -36.505 | d11 | air |  |
| 12 | -15.401 | 1.4 | 1.62041 / 60.35 | element 7 |
| 13 | -21.383 | 0.2 | air |  |
| 14 | 192.37 | 1.97 | 1.56883 / 56.04 | element 8 |
| 15 | -114.444 | d15 | air |  |
| 16 | 25.468 | 5.97 | 1.497 / 81.61 | element 9 |
| 17 | -52.448 | 4.81 | air |  |
| 18 | 66.245 | 3 | 1.58913 / 61.24 | element 10 |
| 19 | -47.282 | 1.13 | air | asphere |
| 20 | -28.049 | 2.08 | 1.8042 / 46.49 | element 11 |
| 21 | 74.217 | 7.09 | air |  |
| 22 | -77.515 | 3.07 | 1.734 / 51.04 | element 12 |
| 23 | -26.244 | 0.2 | air |  |
| 24 | 180.808 | 1.4 | 1.834 / 37.35 | element 13 |
| 25 | 21.233 | 6.95 | 1.497 / 81.61 | element 14 |
| 26 | -34.457 | d26 | air |  |
| 27 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 28 | -44 | 0.66 | air |  |
| 29 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.43935 | 4.26893E-05 | -1.16324E-07 | 1.32168E-09 | -8.13896E-12 | 2.73743E-14 |
| 19 | 5.8241 | 3.1796E-05 | -1.593E-09 | 7.195969E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.88 | mm | 0.0635 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 22.08 | mm | 0.0883 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.74 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 17 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
