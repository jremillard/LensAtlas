# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.673 to 4.392

- lens: US6483648B1/example-3
- source: US6483648B1
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.673 to 4.392
- half_field_deg: 12.45 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.673 to 4.392, with a half field of
12.45 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.673 | not given | 1.2 | 23.4 | 1.634 | 22.958 | 34.751 |
| 2 | 45.5 | 3.897 | 12.45 | 21.15 | 8.306 | 11.062 | 15.281 | 47.054 |
| 3 | 140.5 | 4.392 | 4.1 | 33.259 | 1.122 | 38.777 | 1.9 | 45.988 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.318 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 45.943 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -421.79 | 0.1 | air |  |
| 4 | 38.485 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 159.848 | d5 | air |  |
| 6 | -1925.623 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 18.057 | 5.976 | air |  |
| 8 | -27.494 | 0.8 | 1.762 / 40.1 | element 5, asphere |
| 9 | 26.944 | 0.222 | air |  |
| 10 | 29.107 | 5.678 | 1.84666 / 23.78 | element 6 |
| 11 | -14.567 | 0.85 | 1.801 / 34.97 | element 7 |
| 12 | 81.707 | d12 | air |  |
| 13 | infinity | 0.85 | air |  |
| 14 | 20.47 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 15 | -30.742 | d15 | air |  |
| 16 | -50.5 | 0.85 | 1.7859 / 44.2 | element 9 |
| 17 | 179.821 | d17 | air |  |
| 18 | 37.947 | 6.017 | 1.497 / 81.54 | element 10 |
| 19 | -27.466 | 0.7 | 1.80518 / 25.42 | element 11 |
| 20 | -78.435 | 0.1 | air |  |
| 21 | 54.447 | 2.974 | 1.60311 / 60.64 | element 12, asphere |
| 22 | -106.59 | d22 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.065E-05 | -3.5562E-09 | 1.0752E-10 | 0 |
| 8 | 0 | -2.7627E-05 | -1.3305E-07 | -2.4215E-10 | 9.0912E-12 |
| 14 | 0 | -2.5925E-05 | -4.5685E-08 | 4.1569E-10 | -3.7206E-12 |
| 21 | 0 | 7.8335E-06 | -2.1504E-08 | 1.1794E-10 | -6.0983E-15 |
| 22 | 0 | 1.8613E-05 | -2.3916E-08 | 1.1243E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 34.751 | mm | 0.08616 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.054 | mm | 0.273 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 45.988 | mm | 0.843 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A10 of surface 6 is printed as 9.2537 x 10^-12, the same number as at surface
  8 in example 2. With it the rays at the edge miss the focus; without it they meet, so the term is
  left out. Its true value is not known.
- The field angle at the wide end is printed as 51.6 degrees; about 74 fits the other examples, so
  none is given.
- The index of surface 11 is printed as "-1.80100"; the dash is not a sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
