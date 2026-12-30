# Zoom lens, 8 elements, 39.8996 to 123.499 mm, f/5.88 to 12.02

- lens: US6577452B2/embodiment-5
- source: US6577452B2
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.8996 to 123.499
- f_number: 5.88 to 12.02
- half_field_deg: 27.62 to 9.66
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 39.8996 to 123.499 mm at f/5.88 to 12.02, with
a half field of 27.62 to 9.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39.8996 | 5.88 | 27.62 | 1.3 | 13.1511 | 11.3138 |
| 2 | 81.446 | 9.88 | 14.405 | 7.5808 | 4.9841 | 36.6501 |
| 3 | 123.499 | 12.02 | 9.66 | 13.2412 | 0.4 | 56.7082 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0717 | 2.8 | 1.497 / 81.61 | element 1 |
| 2 | -35.4061 | 0.8 | 1.72825 / 28.46 | element 2 |
| 3 | -87.2408 | d3 | air |  |
| 4 | -18.624 | 0.8 | 1.83481 / 42.72 | element 3 |
| 5 | 14.3957 | 2.4 | 1.69895 / 30.13 | element 4 |
| 6 | -74.4365 | 3.25 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 24.4694 | 2.35 | 1.497 / 81.61 | element 5 |
| 9 | -8.5451 | 0.8 | 1.6935 / 53.31 | element 6 |
| 10 | -12.206 | 0.1 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -100 | 2.35 | 1.68893 / 31.16 | element 7, asphere |
| 13 | -30.6295 | 4 | air | asphere |
| 14 | -9.3877 | 1 | 1.755 / 52.32 | element 8 |
| 15 | -80.823 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -2.4985 | -1.2547E-04 | 1.0894E-06 | -7.0719E-08 | 1.6096E-09 |
| 12 | -10 | 4.9076E-05 | -6.0663E-08 | -1.6348E-08 | 1.6326E-10 |
| 13 | 10 | -2.2953E-07 | 6.7909E-07 | -3.1145E-08 | 1.9213E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.8996 | mm | 0.16 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.3138 | mm | 0.2393976 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 81.446 | mm | 0.326 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.6501 | mm | 0.488676 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 123.499 | mm | 0.494 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.7082 | mm | 0.740994 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes the conic constant as kappa in 1 - kappa c² y²; the table here gives K = kappa -
  1.
- The table was read by an AI from the text of the patent and traced before it was taken.
