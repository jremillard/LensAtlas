# Zoom projection lens, 13 elements, 15.91 to 30.75 mm, f/2.29 to 3.13

- lens: US7619831B2/table-1
- source: US7619831B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.75
- f_number: 2.29 to 3.13
- half_field_deg: 32.96 to 18.19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.75 mm at f/2.29 to 3.13. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d11 | d23 | d25 |
|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 32.96 | 23.72 | 35.29 | 0.4883877 |
| 2 | 23.86 | 2.73 | 23.1 | 8.08 | 47.93 | 0.4742771 |
| 3 | 30.75 | 3.13 | 18.19 | 1.05 | 58.97 | 0.4568693 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.458 | 2.19 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 15.254 | 5.8 | air |  |
| 3 | -38.182 | 1.8 | 1.7725 / 49.65 | element 2 |
| 4 | 28.522 | 6.92 | 1.702 / 40.18 | element 3 |
| 5 | -31.788 | 3.24 | air |  |
| 6 | -14.313 | 3.33 | 1.7725 / 49.65 | element 4 |
| 7 | -30.699 | 0.2 | air |  |
| 8 | 151.603 | 4.13 | 1.68893 / 31.16 | element 5 |
| 9 | -25.403 | 1.1 | air |  |
| 10 | -22.338 | 2 | 1.6932 / 33.7 | element 6 |
| 11 | -60.577 | d11 | air |  |
| 12 | 26.472 | 5.66 | 1.497 / 81.61 | element 7 |
| 13 | -83.412 | 0.2 | air |  |
| 14 | 31.252 | 3.67 | 1.48749 / 70.45 | element 8 |
| 15 | 133.171 | 3.91 | air |  |
| 16 | -37.391 | 1.65 | 1.8042 / 46.49 | element 9 |
| 17 | 19.157 | 5.34 | 1.5176 / 63.5 | element 10 |
| 18 | -119.416 | 0.2 | air | asphere |
| 19 | 33.518 | 6.25 | 1.53172 / 48.87 | element 11 |
| 20 | -28.338 | 0.2 | air |  |
| 21 | -270.436 | 1.57 | 1.7995 / 42.35 | element 12 |
| 22 | 18.929 | 7.97 | 1.48749 / 70.45 | element 13 |
| 23 | -33.456 | d23 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -84.404 | 6.5624E-05 | -2.5902E-07 | 1.9615E-09 | -8.5936E-12 | 2.0275E-14 |
| 18 | -48.688 | 2.138E-05 | 1.0915E-08 | -5.4201E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 23.86 | mm | 0.0954 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30.75 | mm | 0.123 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
