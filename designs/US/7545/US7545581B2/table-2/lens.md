# Zoom projection lens, 13 elements, 15.93 to 30.81 mm, f/2.29 to 3.3

- lens: US7545581B2/table-2
- source: US7545581B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.93 to 30.81
- f_number: 2.29 to 3.3
- half_field_deg: 33.01 to 18.43
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.93 to 30.81 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d21 | d25 |
|---|---|---|---|---|---|---|
| 1 | 15.93 | 2.29 | 33.01 | 25.57 | 34.07 | 0.4922002 |
| 2 | 23.93 | 2.72 | 23.26 | 8.6 | 47.36 | 0.4797895 |
| 3 | 30.81 | 3.3 | 18.43 | 1.07 | 58.78 | 0.4589577 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.887 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 13.798 | 5.43 | air |  |
| 3 | -331.371 | 1.84 | 1.713 / 53.93 | element 2 |
| 4 | 26.839 | 4.84 | 1.7552 / 27.52 | element 3 |
| 5 | -108.172 | 4.78 | air |  |
| 6 | -14.114 | 7.08 | 1.8042 / 46.49 | element 4 |
| 7 | -33.941 | 0.2 | air |  |
| 8 | 988.991 | 2.57 | 1.8045 / 39.63 | element 5 |
| 9 | -64.114 | d9 | air |  |
| 10 | 28.159 | 6.07 | 1.497 / 81.61 | element 6 |
| 11 | -110.424 | 0.23 | air |  |
| 12 | 38.88 | 4.18 | 1.497 / 81.61 | element 7 |
| 13 | 206.915 | 6.58 | air |  |
| 14 | -33.87 | 1.07 | 1.788 / 47.5 | element 8 |
| 15 | 21.455 | 4.68 | 1.58313 / 59.46 | element 9 |
| 16 | -229.966 | 0.21 | air | asphere |
| 17 | 34.855 | 6.31 | 1.5168 / 64.2 | element 10 |
| 18 | -29.433 | 0.29 | air |  |
| 19 | -436.35 | 1.2 | 1.8042 / 46.49 | element 11 |
| 20 | 20.695 | 7.93 | 1.48749 / 70.45 | element 12 |
| 21 | -31.056 | d21 | air |  |
| 22 | -100 | 3 | 1.8042 / 46.49 | element 13 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -19.025 | 5.2119E-05 | -1.05056E-07 | 6.14188E-10 | -1.87554E-12 | 4.05243E-15 |
| 16 | -22.6029 | 2.51165E-05 | 4.88938E-09 | -1.99229E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.93 | mm | 0.0637 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 23.93 | mm | 0.0957 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.81 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
