# Zoom lens, 8 elements, 7.13 to 20.74 mm, f/2.06 to 2.74

- lens: US6456441B2/example-1
- source: US6456441B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.13 to 20.74
- f_number: 2.06 to 2.74
- half_field_deg: 32.55 to 12.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 7.13 to 20.74 mm at f/2.06
to 2.74, with a half field of 32.55 to 12.35 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.13 | 2.06 | 32.55 | 0.6 | 24.2 | 6.19 | 1.99 | 1.993291 |
| 2 | 9.84 | not given | not given | 4.87 | 15.77 | 7.49 | 2.61 | 1.997348 |
| 3 | 12.16 | not given | not given | 7.82 | 10.99 | 8.23 | 3.24 | 1.995964 |
| 4 | 16.95 | not given | not given | 12.98 | 4.86 | 9.58 | 4.38 | 1.985869 |
| 5 | 20.74 | 2.74 | 12.35 | 16.82 | 2.38 | 11.17 | 4.72 | 1.984639 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.187 | 3.59 | 1.51633 / 64.1 | element 1 |
| 2 | -270.444 | d2 | air |  |
| 3 | 47.518 | 1.1 | 1.7495 / 35.3 | element 2 |
| 4 | 12.465 | 3.92 | air |  |
| 5 | -110.261 | 1 | 1.6935 / 53.2 | element 3 |
| 6 | 12.868 | 1.92 | air |  |
| 7 | 16.074 | 2.52 | 1.84666 / 23.9 | element 4 |
| 8 | 58.74 | d8 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 9.555 | 3.24 | 1.883 / 40.8 | element 5 |
| 11 | 152.382 | 0.2 | air |  |
| 12 | 10.734 | 2.33 | 1.7433 / 49.3 | element 6, asphere |
| 13 | -21.53 | 0.5 | 1.84666 / 23.9 | element 7 |
| 14 | 5.998 | d14 | air |  |
| 15 | 14.605 | 2.81 | 1.8061 / 40.7 | element 8, asphere |
| 16 | -2569.904 | d16 | air |  |
| 17 | infinity | 3.39 | 1.51633 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.58879 | -2.3434E-04 | -7.1248E-06 | 1.9697E-07 | -7.0817E-09 |
| 15 | 0.76056 | -7.745E-05 | 1.6084E-07 | -4.601E-09 | 5.9585E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.13 | mm | 0.0285 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 9.84 | mm | 0.0394 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 12.16 | mm | 0.0486 | printed | Example 1 in text.md |
| f_4 | focal length | position 4 | 16.95 | mm | 0.0678 | printed | Example 1 in text.md |
| f_5 | focal length | position 5 | 20.74 | mm | 0.083 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: B (A4) of surface 15 is printed as -7.7450e-04 and taken as -7.7450e-05
  (example 2 has -7.9908e-05). The light is then sharp within 0.01 mm at all five positions; as
  printed it misses by up to 0.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
