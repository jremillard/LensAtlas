# Zoom lens for a compact camera, 7 elements, 39 to 141 mm, f/4.21 to 11.01

- lens: US6108137A/example-10
- source: US6108137A
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 141
- f_number: 4.21 to 11.01
- half_field_deg: 27.885 to 8.58
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera, with three groups (positive, positive, negative) that all
move. 7 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.21 | 27.885 | 2 | 17.9784 | 8.0035 |
| 2 | 70 | 6.5 | 16.57 | 13.603 | 8.6935 | 30.1522 |
| 3 | 100 | 8.39 | 11.91 | 20.8991 | 4.4959 | 49.3249 |
| 4 | 141 | 11.01 | 8.58 | 25.611 | 1.3 | 75.7899 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.1462 | 0.9 | 1.80610 / 33.27 | element 1 |
| 2 | -71.8252 | 0.1 | air |  |
| 3 | 38.067 | 2.25 | 1.48749 / 70.45 | element 2 |
| 4 | -63.4307 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -13.687 | 2.6 | 1.48749 / 70.45 | element 3 |
| 7 | 39.4587 | 0.25 | air |  |
| 8 | 14.9555 | 3 | 1.83400 / 37.35 | element 4 |
| 9 | 8.6443 | 3.35 | 1.60602 / 57.44 | element 5 |
| 10 | -15.4581 | d10 | air | asphere |
| 11 | -45.113 | 2.05 | 1.82027 / 29.69 | element 6, asphere |
| 12 | -34.5223 | 3.8 | air |  |
| 13 | -14.8782 | 1 | 1.61800 / 63.38 | element 7 |
| 14 | 475.6232 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.8467 | 3.37741E-05 | -7.14968E-07 | 4.16856E-08 | -9.59376E-10 |
| 11 | -10 | 1.46141E-05 | -2.41367E-08 | 3.45157E-10 | 4.52606E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Tables 10a to 10c in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Tables 10a to 10c in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | Tables 10a to 10c in text.md |
| f_4 | focal length | position 4 | 141 | mm | 0.564 | printed | Tables 10a to 10c in text.md |
| bf_1 | back focal distance | position 1 | 8.0035 | mm | 0.02 | printed | Tables 10a to 10c in text.md |
| bf_2 | back focal distance | position 2 | 30.1522 | mm | 0.03 | printed | Tables 10a to 10c in text.md |
| bf_3 | back focal distance | position 3 | 49.3249 | mm | 0.049 | printed | Tables 10a to 10c in text.md |
| bf_4 | back focal distance | position 4 | 75.7899 | mm | 0.076 | printed | Tables 10a to 10c in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -9.59376E-13 for A10 of surface 10. It is -9.59376E-10: only then the lens is
  sharp to the edge of the aperture, and example 9 has -1.4398E-9.
- The table was read by an AI from the text of the patent and traced before it was taken.
