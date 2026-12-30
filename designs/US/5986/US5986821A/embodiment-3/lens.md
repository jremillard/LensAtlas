# Zoom lens, 7 elements, 29 to 77.5 mm, f/4.18 to 11.17

- lens: US5986821A/embodiment-3
- source: US5986821A
- example: Third embodiment, TABLE 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 77.5
- f_number: 4.18 to 11.17
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries Ltd. from the patent "Two lens group zoom lens system
with a high zooming ratio". It has 7 elements and 1 aspheric surface. The focal length is 29 to 77.5
mm at f/4.18 to 11.17, with a half field of 36 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29 | 4.18 | 36 | 10.4871 | 8.1549 |
| 2 | 77.5 | 11.17 | not given | 2.1896 | 53.088 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.82961 | 1.45 | 1.682 / 30.61 | element 1 |
| 2 | 19.19428 | 1.1129 | air |  |
| 3 | -16.30584 | 2.7502 | 1.835 / 42.98 | element 2 |
| 4 | 8.74664 | 0.0278 | air |  |
| 5 | 8.74664 | 3.2112 | 1.497 / 81.61 | element 3 |
| 6 | -14.05729 | 2 | air |  |
| 7 | 24.79135 | 3.4 | 1.555 / 56.75 | element 4 |
| 8 | -13.77877 | 0.7 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -48.27016 | 2.75 | 1.73361 / 34.15 | element 5 |
| 11 | -14.31991 | 1.9421 | air |  |
| 12 | -11.29668 | 0.8 | 1.835 / 42.98 | element 6, asphere |
| 13 | -24.27405 | 1.412 | air |  |
| 14 | -13.75348 | 0.8 | 1.835 / 42.98 | element 7 |
| 15 | -150.32928 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.17577719 | 3.168662529001E-05 | -2.276086369473E-07 | 7.881860683163E-10 | 8.019071244886E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Third embodiment, TABLE 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.1549 | mm | 0.174 | printed | Third embodiment, TABLE 5 in text.md |
| f_2 | focal length | position 2 | 77.5 | mm | 0.31 | printed | Third embodiment, TABLE 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 53.088 | mm | 0.465 | printed | Third embodiment, TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The largest back focal length D2 is printed as 54.0880 mm. Used here: 53.088 mm. The table gives
  53.165, and the total length in table 11 (Lt/ft = 1.002) fits 53.088 and not 54.088.
- The table was read by an AI from the text of the patent and traced before it was taken.
