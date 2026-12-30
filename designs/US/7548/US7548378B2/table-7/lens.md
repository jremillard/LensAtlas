# Zoom projection lens, 15 elements, 15.87 to 30.68 mm, f/2.29 to 3.28

- lens: US7548378B2/table-7
- source: US7548378B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.87 to 30.68
- f_number: 2.29 to 3.28
- half_field_deg: 33.12 to 18.445
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.87 to 30.68 mm at f/2.29 to 3.28. The last two surfaces are the cover glass of the display.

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

| position | focal length | F-number | half field (deg) | d2 | d10 | d14 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.87 | 2.29 | 33.12 | 1.42 | 6.56 | 24.05 | 34 | 0.5009184 |
| 2 | 22.23 | 2.68 | 24.63 | 6.68 | 4.92 | 11.05 | 43.37 | 0.5062202 |
| 3 | 30.68 | 3.28 | 18.445 | 4.16 | 3.63 | 0.79 | 57.44 | 0.5036634 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.982 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 68.43 | 2 | 1.8061 / 40.73 | element 2 |
| 4 | 12.5 | 5.65 | air | asphere |
| 5 | -37.456 | 1.5 | 1.834 / 37.35 | element 3 |
| 6 | 51.23 | 4.91 | 1.58144 / 40.89 | element 4 |
| 7 | -22.203 | 1.92 | 1.8042 / 46.49 | element 5 |
| 8 | -172.153 | 0.2 | air |  |
| 9 | 80.189 | 3.45 | 1.69895 / 30.05 | element 6 |
| 10 | -34.385 | d10 | air |  |
| 11 | -15.385 | 1.4 | 1.58913 / 61.25 | element 7 |
| 12 | -26.822 | 0.2 | air |  |
| 13 | -1283.591 | 1.94 | 1.834 / 37.35 | element 8 |
| 14 | -71.506 | d14 | air |  |
| 15 | 32.226 | 4.87 | 1.497 / 81.61 | element 9 |
| 16 | -75.511 | 0.2 | air |  |
| 17 | 25.156 | 2.5 | 1.48749 / 70.45 | element 10 |
| 18 | 36.495 | 12.02 | air |  |
| 19 | -97.372 | 2 | 1.58913 / 61.25 | element 11, asphere |
| 20 | -91.731 | 1 | air |  |
| 21 | -48.39 | 1.4 | 1.8061 / 33.27 | element 12 |
| 22 | 28.747 | 5.8 | 1.497 / 81.61 | element 13 |
| 23 | -31.122 | 1 | air |  |
| 24 | -57.378 | 4 | 1.48749 / 70.45 | element 14 |
| 25 | -20.173 | d25 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 27 | -44 | 0.66 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -4.93597E-05 | -4.83959E-08 | -5.09728E-09 | 4.27287E-11 | -2.54567E-13 |
| 19 | 9.42163 | -4.22696E-05 | -3.11275E-08 | 1.64834E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.87 | mm | 0.0635 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 22.23 | mm | 0.0889 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 30.68 | mm | 0.123 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names surface 422 (row 20) for the second set of aspheric terms. Traced there, the
  picture is not sharp anywhere. On surface 421 (row 19), the other face of the same element, it is
  sharp to about 0.02 mm over the whole field at all positions, so the terms are listed there.
- Surface 15 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
