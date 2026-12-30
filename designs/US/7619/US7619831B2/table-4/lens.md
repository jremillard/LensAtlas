# Zoom projection lens, 12 elements, 15.91 to 30.75 mm, f/2.29 to 3.3

- lens: US7619831B2/table-4
- source: US7619831B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.75
- f_number: 2.29 to 3.3
- half_field_deg: 32.98 to 18.19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.75 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d9 | d21 | d23 |
|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 32.98 | 21.61 | 34 | 0.5008734 |
| 2 | 23.87 | 2.83 | 23.065 | 7.39 | 46.72 | 0.490493 |
| 3 | 30.75 | 3.3 | 18.19 | 1.03 | 57.78 | 0.4689661 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.02 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 13.573 | 5.2 | air |  |
| 3 | -59.342 | 4.33 | 1.713 / 53.93 | element 2 |
| 4 | 31.127 | 9.9 | 1.7552 / 27.52 | element 3 |
| 5 | -58.376 | 1.92 | air |  |
| 6 | -15.67 | 2.07 | 1.8042 / 46.49 | element 4 |
| 7 | -35.199 | 0.2 | air |  |
| 8 | 313.608 | 2.93 | 1.58144 / 40.89 | element 5 |
| 9 | -46.397 | d9 | air |  |
| 10 | 20.936 | 5.67 | 1.48749 / 70.45 | element 6 |
| 11 | -159.382 | 0.2 | air |  |
| 12 | 34.744 | 3.97 | 1.497 / 81.61 | element 7 |
| 13 | -104.239 | 1.98 | air |  |
| 14 | -52.089 | 1.2 | 1.7859 / 43.93 | element 8 |
| 15 | 28.401 | 3.26 | 1.5425 / 62.9 | element 9 |
| 16 | -298.344 | 4.89 | air | asphere |
| 17 | -126.919 | 1.2 | 1.7995 / 42.35 | element 10 |
| 18 | 27.944 | 5.86 | 1.48749 / 70.45 | element 11 |
| 19 | -30.841 | 0.2 | air |  |
| 20 | -412.399 | 4.14 | 1.497 / 81.61 | element 12 |
| 21 | -29.051 | d21 | air |  |
| 22 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -12.286 | 4.9046E-05 | -8.6033E-08 | 5.3585E-10 | -1.6145E-12 | 3.5998E-15 |
| 16 | -76.171 | 4.8315E-05 | 2.4385E-08 | 2.5682E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 23.87 | mm | 0.0955 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 30.75 | mm | 0.123 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
