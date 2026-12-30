# Zoom projection lens, 12 elements, 15.88 to 30.6 mm, f/2.29 to 3.24

- lens: US7548379B2/table-1
- source: US7548379B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.88 to 30.6
- f_number: 2.29 to 3.24
- half_field_deg: 33.055 to 18.295
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.88 to 30.6 mm at f/2.29 to 3.24. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d9 | d13 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 15.88 | 2.29 | 33.055 | 4.26 | 25.64 | 34.03 | 0.4930343 |
| 2 | 22.09 | 2.69 | 24.815 | 3.89 | 11.05 | 43.48 | 0.4834494 |
| 3 | 30.6 | 3.24 | 18.295 | 3.45 | 0.79 | 56.49 | 0.4569393 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.63 | 1.95 | 1.8061 / 40.4 | element 1, asphere |
| 2 | 16.233 | 5.18 | air |  |
| 3 | -38.05 | 1.4 | 1.8042 / 46.49 | element 2 |
| 4 | 25.34 | 6.43 | 1.53172 / 48.84 | element 3 |
| 5 | -15.821 | 0.8 | air |  |
| 6 | -13.675 | 1.35 | 1.8042 / 46.49 | element 4 |
| 7 | -42.834 | 0.2 | air |  |
| 8 | 385.316 | 3.04 | 1.78472 / 25.72 | element 5 |
| 9 | -30.519 | d9 | air |  |
| 10 | -17.384 | 1.35 | 1.755 / 52.32 | element 6 |
| 11 | -25.782 | 0.2 | air |  |
| 12 | -997.675 | 2.17 | 1.497 / 81.61 | element 7 |
| 13 | -54.619 | d13 | air |  |
| 14 | 24.103 | 5.76 | 1.497 / 81.61 | element 8 |
| 15 | -54.848 | 5.75 | air |  |
| 16 | -37.753 | 2 | 1.801 / 34.97 | element 9 |
| 17 | -66.899 | 8.26 | air | asphere |
| 18 | -245.037 | 3.44 | 1.6398 / 34.57 | element 10 |
| 19 | -28.535 | 0.2 | air |  |
| 20 | -985.783 | 3 | 1.8061 / 33.27 | element 11 |
| 21 | 18.506 | 6.77 | 1.497 / 81.61 | element 12 |
| 22 | -41.506 | d22 | air |  |
| 23 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.157 | 3.9418E-05 | -8.5025E-08 | 1.0953E-09 | -6.49E-12 | 2.2059E-14 |
| 17 | 0 | 2.3654E-05 | 1.8523E-08 | 3.1479E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.88 | mm | 0.0635 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 22.09 | mm | 0.0884 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.6 | mm | 0.122 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
