# Zoom lens, 5 elements, 31.8852 to 60.626 mm, f/4.7 to 9

- lens: US5796527A/embodiment-1
- source: US5796527A
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.8852 to 60.626
- f_number: 4.7 to 9
- half_field_deg: 33.9 to 19.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Small zoom optical system". It has 5 elements and
2 aspheric surfaces. The focal length is 31.8852 to 60.626 mm at f/4.7 to 9, with a half field of
33.9 to 19.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 31.8852 | 4.7 | 33.9 | 12.023 | 7.4323 |
| 2 | 45.0084 | 6.7 | 25.6 | 6.6477 | 21.2242 |
| 3 | 60.626 | 9 | 19.65 | 3.2833 | 37.6376 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.5999 | 1.25 | 1.7552 / 27.6 | element 1 |
| 2 | -52.0091 | 0.13 | air |  |
| 3 | 24.7192 | 2.5 | 1.58518 / 30.2 | element 2, asphere |
| 4 | 21.1132 | 3.75 | air |  |
| 5 | 71.6442 | 3.75 | 1.5168 / 64.1 | element 3 |
| 6 | -11.5045 | 0.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -23.9283 | 2.5 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -19.0291 | 5 | air |  |
| 10 | -11.5227 | 1.5 | 1.72 / 50.2 | element 5 |
| 11 | -50.8983 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.5067E-04 | -6.6572E-07 | -3.153E-08 | 2.0483E-10 |
| 8 | 0 | 4.7425E-05 | -7.0025E-07 | 2.0154E-08 | -1.2378E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.8852 | mm | 0.128 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.4323 | mm | 0.1913112 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 45.0084 | mm | 0.18 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.2242 | mm | 0.2700504 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 60.626 | mm | 0.243 | printed | Embodiment 1, table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 37.6376 | mm | 0.363756 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0062 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
