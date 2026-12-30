# Zoom lens, 2 elements, 4.55 to 10 mm, f/2.8 to 3.18

- lens: US6094314A/example-3
- source: US6094314A
- example: Example 3 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 10
- f_number: 2.8 to 3.18
- half_field_deg: 33.9 to 17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 2 elements and 3
aspheric surfaces. The focal length is 4.55 to 10 mm at f/2.8 to 3.18, with a half field of 33.9 to
17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d5 | d8 |
|---|---|---|---|---|---|---|
| 1 | 4.55 | 2.8 | 33.9 | 46.4554 | 6.309 | 9.69 |
| 2 | 7 | 2.97 | 23.6 | 25.1017 | 8.124 | 9.69 |
| 3 | 10 | 3.18 | 17 | 13.2045 | 10.347 | 9.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.632162 | 2.230566 | 1.664459 / 35.81 | element 1 |
| 2 | 13.639534 | d2 | air | asphere |
| 3 | infinity | 1.660682 | air | stop |
| 4 | -30.89272 | 6.409483 | 1.49241 / 57.66 | element 2, asphere |
| 5 | -6.140606 | d5 | air |  |
| 6 | 78481.837471 | 0 | 1001 / -3.453391 | diffractive layer, asphere |
| 7 | infinity | 1.5 | 1.49241 / 57.66 | plate |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.07941287 | -8.808001E-08 | -5.903164E-07 | 3.804484E-09 | -1.591253E-11 |
| 4 | 17.11194 | -1.193943E-03 | -2.782196E-05 | -1.155262E-06 | -7.857594E-08 |
| 6 | 62.45612 | -1.736043E-08 | -3.905838E-09 | 2.548671E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.69 | mm | 0.05 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.028 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 9.69 | mm | 0.05 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 9.69 | mm | 0.05 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a layer without thickness and with
  index 1001 at the d line (ultra-high index method), one face of which is an asphere with a tiny
  difference in shape. In the real lens a grating on the flat plate behind it does this.
- The table prints minus signs in front of some indices. They are the hyphens of the layout.
- The table was read by an AI from the text of the patent and traced before it was taken.
