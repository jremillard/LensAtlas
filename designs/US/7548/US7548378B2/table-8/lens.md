# Zoom projection lens, 15 elements, 15.88 to 30.68 mm, f/2.29 to 3.27

- lens: US7548378B2/table-8
- source: US7548378B2
- example: Table 8 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.88 to 30.68
- f_number: 2.29 to 3.27
- half_field_deg: 33.095 to 18.465
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 15 elements and 2 aspheric surfaces. The focal length is
15.88 to 30.68 mm at f/2.29 to 3.27. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.88 | 2.29 | 33.095 | 1.36 | 4.33 | 25.85 | 34 | 0.4927498 |
| 2 | 22.27 | 2.69 | 24.625 | 6.65 | 3.78 | 11.68 | 43.43 | 0.4740715 |
| 3 | 30.68 | 3.27 | 18.465 | 4.1 | 3.34 | 0.79 | 57.3 | 0.4535939 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.437 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 83.959 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.236 | 5.58 | air |  |
| 5 | -32.917 | 1.5 | 1.694 / 56.3 | element 3 |
| 6 | 84.68 | 0.7 | air |  |
| 7 | infinity | 5.41 | 1.59551 / 39.22 | element 4 |
| 8 | -12.904 | 1.5 | 1.834 / 37.35 | element 5 |
| 9 | -62.022 | 0.2 | air |  |
| 10 | 507.965 | 2.74 | 1.84666 / 23.78 | element 6 |
| 11 | -36.035 | d11 | air |  |
| 12 | -16.463 | 1.4 | 1.72825 / 28.32 | element 7 |
| 13 | -24.983 | 0.2 | air |  |
| 14 | -5436.229 | 1.94 | 1.8061 / 33.27 | element 8 |
| 15 | -74.19 | d15 | air |  |
| 16 | 24.23 | 5.21 | 1.497 / 81.61 | element 9 |
| 17 | -163.779 | 0.2 | air |  |
| 18 | 37.82 | 2.95 | 1.48749 / 70.45 | element 10 |
| 19 | 285.179 | 8.4 | air |  |
| 20 | -66.342 | 2 | 1.7433 / 49.33 | element 11, asphere |
| 21 | 74.637 | 2.83 | air |  |
| 22 | -93.901 | 1.4 | 1.8061 / 33.27 | element 12 |
| 23 | 28.321 | 4.93 | 1.48749 / 70.45 | element 13 |
| 24 | -32.593 | 0.61 | air |  |
| 25 | -283.159 | 4.81 | 1.497 / 81.61 | element 14 |
| 26 | -20.72 | d26 | air |  |
| 27 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 28 | -44 | 0.66 | air |  |
| 29 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.947933 | 3.50617E-05 | -1.07994E-07 | 1.0474E-09 | -5.70307E-12 | 1.51835E-14 |
| 20 | 2.99018 | -4.12848E-05 | -1.59851E-08 | 1.61039E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.88 | mm | 0.0635 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 22.27 | mm | 0.0891 | printed | Table 8 in text.md |
| f_3 | focal length | position 3 | 30.68 | mm | 0.123 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 21: the patent prints the radius -74.637. With that the focal lengths would be 20 % short.
  With 74.637 all three printed focal lengths are met and the image stays in place, so the minus
  sign is a misprint.
- The patent names surface 422 (row 21) for the second set of aspheric terms. Traced there, the
  picture is not sharp anywhere. On surface 421 (row 20), the other face of the same element, it is
  sharp to about 0.02 mm over the whole field at all positions, so the terms are listed there.
- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
