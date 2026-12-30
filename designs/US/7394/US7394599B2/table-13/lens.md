# Zoom projection lens, 13 elements, 15.92 to 30.85 mm, f/2.29 to 3.3

- lens: US7394599B2/table-13
- source: US7394599B2
- example: Table 13 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.92 to 30.85
- f_number: 2.29 to 3.3
- half_field_deg: 33.02 to 18.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.92 to 30.85 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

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
| 1 | 15.92 | 2.29 | 33.02 | 1.28 | 25.65 | 34 | 0.5029274 |
| 2 | 23.91 | 2.8 | 23.14 | 5.11 | 9.27 | 46.55 | 0.5064653 |
| 3 | 30.85 | 3.3 | 18.41 | 1.04 | 1.07 | 58.82 | 0.5083833 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.308 | 2.5 | 1.48749 / 70.45 | element 1 |
| 2 | -247.782 | d2 | air |  |
| 3 | 66.694 | 2 | 1.8061 / 40.71 | element 2, asphere |
| 4 | 13.492 | 5.11 | air |  |
| 5 | -58.379 | 5.02 | 1.6968 / 55.48 | element 3 |
| 6 | 44.696 | 4.8 | 1.69895 / 30.05 | element 4 |
| 7 | -44.202 | 2.07 | air |  |
| 8 | -14.497 | 4.61 | 1.8042 / 46.49 | element 5 |
| 9 | -33.946 | 0.2 | air |  |
| 10 | 375.183 | 2.67 | 1.8061 / 33.27 | element 6 |
| 11 | -60.404 | d11 | air |  |
| 12 | 30.076 | 5.11 | 1.64 / 60.21 | element 7 |
| 13 | -79.689 | 8.36 | air |  |
| 14 | -26.874 | 1 | 1.744 / 44.9 | element 8 |
| 15 | 26.703 | 4.31 | 1.51633 / 64.06 | element 9 |
| 16 | -72.169 | 0.2 | air | asphere |
| 17 | 40.171 | 7.04 | 1.497 / 81.61 | element 10 |
| 18 | -23.33 | 3.83 | air |  |
| 19 | -469.497 | 1.21 | 1.8042 / 46.49 | element 11 |
| 20 | 21.489 | 8.12 | 1.48749 / 70.45 | element 12 |
| 21 | -30.814 | d21 | air |  |
| 22 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -25.0855 | 4.26023E-05 | -8.71624E-08 | 4.27111E-10 | -1.00034E-12 | 1.88512E-15 |
| 16 | -47.1663 | 1.63948E-05 | 7.99297E-08 | -1.11084E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.92 | mm | 0.0637 | printed | Table 13 in text.md |
| f_2 | focal length | position 2 | 23.91 | mm | 0.0956 | printed | Table 13 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
