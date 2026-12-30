# Zoom lens, 2 elements, 26 to 45 mm, f/10.2 to 13.8

- lens: US5710670A/table-ii
- source: US5710670A
- example: Table II in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26 to 45
- f_number: 10.2 to 13.8
- half_field_deg: 39.75 to 25.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 26 to 45 mm at f/10.2 to 13.8, with a half
field of 39.75 to 25.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 26 | 10.2 | 39.75 | 10.62 | 30.49 |
| 2 | 32.96 | 11.64 | 33.3 | 6.58 | 34.78 |
| 3 | 45 | 13.8 | 25.7 | 2.53 | 42.23 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.406 | 1.5 | 1.49116 / 57.6 | element 1, asphere |
| 2 | 10.025 | d2 | air | asphere |
| 3 | 4.207 | 2.27 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 6.759 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.40389 | -4.8894E-05 | -9.6192E-08 | 0 | 0 |
| 2 | -0.22785 | 1.0231E-04 | -1.2487E-06 | -7.0536E-09 | 0 |
| 3 | 1.28056 | -9.3197E-04 | -1.8598E-04 | 6.1481E-06 | -4.6908E-06 |
| 4 | 6.74359 | 2.4192E-03 | -2.5293E-03 | 1.3952E-03 | -2.4267E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | Table II in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 30.49 | mm | 0.05 | printed | Table II in text.md |
| f_2 | focal length | position 2 | 32.96 | mm | 0.132 | printed | Table II in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.78 | mm | 0.05 | printed | Table II in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | Table II in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.23 | mm | 0.05 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent places the stop about 0.5 mm behind the last lens surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
