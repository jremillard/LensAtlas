# Zoom lens, 11 elements, 38.999 to 153.9623 mm, f/4.55 to 11

- lens: US5630181A/embodiment-4
- source: US5630181A
- example: Table 4, Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.999 to 153.9623
- f_number: 4.55 to 11
- half_field_deg: 29.27 to 7.83
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 38.999 to 153.9623 mm at f/4.55 to 11,
with a half field of 29.27 to 7.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.999 | 4.55 | 29.27 | 2.1456 | 4.3535 | 2.5883 | 17.114 | 7.9514 |
| 2 | 75.6161 | 7.09 | 15.51 | 13.2084 | 2.5478 | 4.3939 | 9.5066 | 27.8832 |
| 3 | 153.9623 | 11 | 7.83 | 25.8788 | 1.8932 | 5.0485 | 2.0194 | 64.4781 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.7895 | 4.291 | 1.48749 / 70.45 | element 1 |
| 2 | -43.149 | 1.388 | 1.84666 / 23.83 | element 2 |
| 3 | -72.4661 | d3 | air |  |
| 4 | -32.7666 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 22.712 | 1.01 | air |  |
| 6 | 19.4978 | 2.777 | 1.80518 / 25.46 | element 4 |
| 7 | -53.2461 | 0.505 | air |  |
| 8 | -21.8572 | 1.01 | 1.835 / 43.97 | element 5 |
| 9 | -953.9896 | d9 | air |  |
| 10 | 1262.136 | 2.019 | 1.48749 / 70.45 | element 6 |
| 11 | -19.4641 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | 25.8759 | 4.418 | 1.48749 / 70.45 | element 7 |
| 14 | -11.8657 | 1.262 | 1.84666 / 23.83 | element 8 |
| 15 | -21.49 | d15 | air |  |
| 16 | -68.3213 | 3.408 | 1.84666 / 23.83 | element 9 |
| 17 | -20.2172 | 1.136 | air |  |
| 18 | -24.2361 | 1.262 | 1.835 / 43.97 | element 10 |
| 19 | -173.3014 | 4.544 | air |  |
| 20 | -13.8093 | 1.515 | 1.757 / 47.71 | element 11 |
| 21 | -57.0356 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.999 | mm | 0.156 | printed | Table 4, Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.9514 | mm | 0.233994 | printed | Table 4, Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 75.6161 | mm | 0.302 | printed | Table 4, Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.8832 | mm | 0.4536966 | printed | Table 4, Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 153.9623 | mm | 0.616 | printed | Table 4, Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.4781 | mm | 0.9237738 | printed | Table 4, Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the index of the last lens is printed 1.72700 and taken as 1.75700, the glass
  with the printed Abbe number.
- Radius 20 is printed -14.8022, copied from the third embodiment, and was calculated as -13.8093.
  With it the focal length of the last group is -25.5325 as printed, and the three focal lengths and
  image distances agree within 0.01 %. With the printed radius they do not fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
