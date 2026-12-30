# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9

- lens: US6055114A/example-5
- source: US6055114A
- example: Example 5 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 37.765 to 6.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 37.765 to
6.12 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 37.765 | 1.5 | 6.4854 | 46.4172 | 28.6418 | 38 |
| 2 | 70 | 2.9 | 16.525 | 24.7479 | 10.902 | 19.1023 | 10.292 | 63.4464 |
| 3 | 140 | 2.9 | 8.435 | 46.6978 | 11.9019 | 8.2148 | 4.0519 | 71.4325 |
| 4 | 194 | 2.9 | 6.12 | 54.5403 | 12.6781 | 1.75 | 1.1 | 72.2311 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.508 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 80.2558 | 1 | air |  |
| 3 | 78.7991 | 10.9 | 1.603 / 65.42 | element 2 |
| 4 | -545.8065 | 0.1 | air |  |
| 5 | 76.2358 | 4.9 | 1.6779 / 55.52 | element 3 |
| 6 | 156.1563 | d6 | air |  |
| 7 | 283.665 | 1.2 | 1.7945 / 45.5 | element 4, asphere |
| 8 | 31.9413 | 6.9 | air |  |
| 9 | -484.3823 | 0.9 | 1.835 / 42.97 | element 5 |
| 10 | 51.0355 | 4.2 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -50.5493 | 1 | 1.6516 / 58.44 | element 7 |
| 13 | 49.4874 | 3.5 | 1.84666 / 23.83 | element 8 |
| 14 | 207.776 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 76.9503 | 3.4 | 1.618 / 63.39 | element 9 |
| 17 | -1359.3209 | 0.1 | air |  |
| 18 | 62.7412 | 7.2 | 1.49782 / 82.52 | element 10 |
| 19 | -56.8763 | 1 | 1.834 / 37.35 | element 11 |
| 20 | -1509.2003 | d20 | air |  |
| 21 | 77.6758 | 3.55 | 1.7433 / 49.23 | element 12, asphere |
| 22 | -197.2597 | 9.7 | air |  |
| 23 | 90.5823 | 9.4 | 1.49782 / 82.52 | element 13 |
| 24 | -40.3677 | 0.1 | air |  |
| 25 | 221.5655 | 1 | 1.80518 / 25.46 | element 14 |
| 26 | 29.1464 | 7.05 | air |  |
| 27 | 88.1519 | 3.6 | 1.84666 / 23.83 | element 15 |
| 28 | -208.3678 | 3.8 | air |  |
| 29 | -45.5235 | 1 | 1.8042 / 46.51 | element 16 |
| 30 | -83.037 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -10 | 7.00492E-07 | -1.14589E-09 | 1.86951E-12 | -1.13237E-15 |
| 21 | 0.13 | -4.86747E-06 | -2.40966E-09 | -7.06837E-13 | -5.58542E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38 | mm | 0.1728 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 63.4464 | mm | 0.42 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.4325 | mm | 0.84 | printed | Example 5 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | Example 5 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 72.2311 | mm | 1.164 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the radii of surfaces 17 and 20 are printed as 1359.3209 and 1509.2003 and
  have lost their minus signs. Then the printed focal length of the fourth group (87.5299), all four
  focal lengths and all image distances follow within 0.003 %.
- Under the table of aspheric terms the conic constants (kappa, -9.000 and 1.1300) are labelled "r".
- The table was read by an AI from the text of the patent and traced before it was taken.
