# Zoom projection lens, 12 elements, 15.91 to 30.74 mm, f/2.29 to 3.23

- lens: US7619831B2/table-2
- source: US7619831B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.74
- f_number: 2.29 to 3.23
- half_field_deg: 32.91 to 18.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 12 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.74 mm at f/2.29 to 3.23. The last two surfaces are the cover glass of the display.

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
| 1 | 15.91 | 2.29 | 32.91 | 25.95 | 34.39 | 0.4840118 |
| 2 | 23.86 | 2.72 | 23.05 | 8.77 | 46.59 | 0.5024717 |
| 3 | 30.74 | 3.23 | 18.17 | 1.08 | 57.22 | 0.5028838 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.631 | 2.32 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 14.917 | 5.27 | air |  |
| 3 | -84.6 | 5.45 | 1.6968 / 55.48 | element 2 |
| 4 | 28.003 | 9.38 | 1.6727 / 32.17 | element 3 |
| 5 | -68.123 | 2.2 | air |  |
| 6 | -15.908 | 4.99 | 1.7725 / 49.65 | element 4 |
| 7 | -34.907 | 0.2 | air |  |
| 8 | 674.587 | 2.69 | 1.6932 / 33.7 | element 5 |
| 9 | -59.759 | d9 | air |  |
| 10 | 27.392 | 5.25 | 1.497 / 81.61 | element 6 |
| 11 | -133.527 | 0.2 | air |  |
| 12 | 34.43 | 3.58 | 1.48749 / 70.45 | element 7 |
| 13 | 222.552 | 5.68 | air |  |
| 14 | -36.244 | 1.5 | 1.8042 / 46.49 | element 8 |
| 15 | 19.263 | 5.27 | 1.58313 / 59.46 | element 9 |
| 16 | -169.916 | 0.2 | air | asphere |
| 17 | 34.307 | 6.41 | 1.58913 / 61.25 | element 10 |
| 18 | -28.074 | 0.2 | air |  |
| 19 | -225.612 | 1.2 | 1.8042 / 46.49 | element 11 |
| 20 | 18.296 | 7.7 | 1.48749 / 70.45 | element 12 |
| 21 | -39.714 | d21 | air |  |
| 22 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -20.089 | 4.3326E-05 | -9.4823E-08 | 5.2426E-10 | -1.657E-12 | 2.9925E-15 |
| 16 | 3.635 | 2.4829E-05 | 9.9398E-09 | -1.8713E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 23.86 | mm | 0.0954 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 30.74 | mm | 0.123 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
