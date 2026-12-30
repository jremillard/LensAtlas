# Zoom lens, 2 elements, 5 to 9 mm, f/2.8 to 2.92

- lens: US6094314A/example-4
- source: US6094314A
- example: Example 4 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 9
- f_number: 2.8 to 2.92
- half_field_deg: 31.5 to 18.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 2 elements and 3
aspheric surfaces. The focal length is 5 to 9 mm at f/2.8 to 2.92, with a half field of 31.5 to 18.8
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 |
|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 31.5 | 28.4191 | 9.19 |
| 2 | 7 | 2.87 | 23.6 | 14.5295 | 10.1 |
| 3 | 9 | 2.92 | 18.8 | 6.813 | 11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.644382 | 2 | 1.49241 / 57.66 | element 1 |
| 2 | 10.17473 | d2 | air | asphere |
| 3 | infinity | 2.703972 | air | stop |
| 4 | -24.280255 | 6.063824 | 1.670029 / 47.25 | element 2, asphere |
| 5 | -6.393905 | 3.791122 | air |  |
| 6 | 89569.502666 | 0 | 1001 / -3.453391 | diffractive layer, asphere |
| 7 | infinity | 1.5 | 1.49241 / 57.66 | plate |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1633465 | 9.26461E-06 | -3.832943E-07 | -1.235999E-08 | 8.779947E-11 |
| 4 | 0.3237935 | -1.424585E-03 | -1.798425E-05 | -2.372833E-07 | -3.022523E-07 |
| 6 | -3.381935 | 2.563489E-08 | -4.567303E-09 | 3.878218E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.19 | mm | 0.05 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.028 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 10.1 | mm | 0.05 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 9 | mm | 0.036 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 11 | mm | 0.05 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a layer without thickness and with
  index 1001 at the d line (ultra-high index method), one face of which is an asphere with a tiny
  difference in shape. In the real lens a grating on the flat plate behind it does this.
- The table prints minus signs in front of some indices. They are the hyphens of the layout.
- The table was read by an AI from the text of the patent and traced before it was taken.
