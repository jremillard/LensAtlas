# Zoom projection lens, 13 elements, 15.97 to 30.98 mm, f/2.29 to 3.37

- lens: US7548378B2/table-12
- source: US7548378B2
- example: Table 12 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.97 to 30.98
- f_number: 2.29 to 3.37
- half_field_deg: 32.925 to 17.985
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.97 to 30.98 mm at f/2.29 to 3.37. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.97 | 2.29 | 32.925 | 1.09 | 2.29 | 25.43 | 34 | 0.479862 |
| 2 | 22.21 | 2.71 | 24.345 | 5.16 | 2.65 | 12.34 | 42.66 | 0.462186 |
| 3 | 30.98 | 3.37 | 17.985 | 2.66 | 3.1 | 0.79 | 56.25 | 0.4818158 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.045 | 2.27 | 1.62041 / 60.35 | element 1 |
| 2 | -297.677 | d2 | air |  |
| 3 | 77.243 | 2 | 1.81474 / 37.03 | element 2, asphere |
| 4 | 13.519 | 5.91 | air |  |
| 5 | -26.677 | 1.5 | 1.70154 / 41.15 | element 3 |
| 6 | 21.247 | 4.35 | 1.80518 / 25.46 | element 4 |
| 7 | -39.37 | 2.73 | air |  |
| 8 | -12.571 | 2.02 | 1.8061 / 40.73 | element 5 |
| 9 | -24.665 | d9 | air |  |
| 10 | -129.317 | 5 | 1.713 / 53.93 | element 6 |
| 11 | -31.038 | d11 | air |  |
| 12 | 25.739 | 5.49 | 1.497 / 81.61 | element 7 |
| 13 | -77.488 | 0.2 | air |  |
| 14 | 33.6 | 2.95 | 1.497 / 81.61 | element 8 |
| 15 | 149.178 | 5.03 | air |  |
| 16 | -31.119 | 4.01 | 1.80139 / 45.45 | element 9 |
| 17 | -77.222 | 2.52 | air | asphere |
| 18 | -158.704 | 2.97 | 1.5168 / 64.2 | element 10 |
| 19 | -23.759 | 0.2 | air |  |
| 20 | -181.225 | 1.4 | 1.8061 / 40.73 | element 11 |
| 21 | 17.3 | 5.67 | 1.48749 / 70.45 | element 12 |
| 22 | -36.254 | d22 | air |  |
| 23 | 50.702 | 3 | 1.8061 / 33.27 | element 13 |
| 24 | infinity | 0.66 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1.9761 | 3.15232E-05 | -1.03019E-07 | 1.35165E-09 | -8.66827E-12 | 2.83638E-14 |
| 17 | 2.01227 | 2.26399E-05 | -6.48867E-09 | -7.77986E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.97 | mm | 0.0639 | printed | Table 12 in text.md |
| f_2 | focal length | position 2 | 22.21 | mm | 0.0888 | printed | Table 12 in text.md |
| f_3 | focal length | position 3 | 30.98 | mm | 0.124 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3 (211): the patent prints A8 = 1.35165E-08. The sister tables have about 1.3E-09, and
  only 1.35165E-09 gives a sharp picture away from the axis (0.01 mm instead of 2 mm).
- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
