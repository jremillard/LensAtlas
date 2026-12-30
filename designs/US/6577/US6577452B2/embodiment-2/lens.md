# Zoom lens, 7 elements, 39.9006 to 123.5027 mm, f/5.75 to 11.97

- lens: US6577452B2/embodiment-2
- source: US6577452B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9006 to 123.5027
- f_number: 5.75 to 11.97
- half_field_deg: 27.6 to 9.685
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 39.9006 to 123.5027 mm at f/5.75 to 11.97,
with a half field of 27.6 to 9.685 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.9006 | 5.75 | 27.6 | 1.8284 | 13.5003 | 11.174 |
| 2 | 69.3874 | 8.83 | 16.73 | 6.3386 | 7.0141 | 30.134 |
| 3 | 123.5027 | 11.97 | 9.685 | 14.0438 | 0.9 | 57.5576 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.1391 | 2.9 | 1.497 / 81.61 | element 1 |
| 2 | -42.548 | 0.8 | 1.6727 / 32.11 | element 2 |
| 3 | -146.3675 | d3 | air |  |
| 4 | -16.2509 | 1.35 | 1.83481 / 42.72 | element 3 |
| 5 | 33.014 | 1.65 | 1.62004 / 36.26 | element 4 |
| 6 | -45.898 | 2.85 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 26.653 | 2.1 | 1.5145 / 63.05 | element 5 |
| 9 | -14.3813 | d9 | air | asphere |
| 10 | -91.5327 | 2.3 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -27 | 3.55 | air | asphere |
| 12 | -9.3994 | 1 | 1.804 / 46.58 | element 7 |
| 13 | -63.6912 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -5 | -1.3843E-04 | 3.5389E-06 | -1.8648E-07 | 4.839E-09 |
| 10 | 6.8116 | 5.2068E-05 | 6.4858E-07 | -2.1377E-08 | 1.8295E-10 |
| 11 | 6.6 | -4.3957E-06 | 1.1262E-06 | -3.0775E-08 | 1.4259E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9006 | mm | 0.16 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.174 | mm | 0.2394036 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 69.3874 | mm | 0.278 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.134 | mm | 0.4163244 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 123.5027 | mm | 0.494 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.5576 | mm | 0.7410162 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes the conic constant as kappa in 1 - kappa c² y²; the table here gives K = kappa -
  1.
- The table was read by an AI from the text of the patent and traced before it was taken.
