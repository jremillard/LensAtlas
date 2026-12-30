# Zoom lens, 2 elements, 5.7 to 9 mm, f/2.8 to 2.85

- lens: US6094314A/example-2
- source: US6094314A
- example: Example 2 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.7 to 9
- f_number: 2.8 to 2.85
- half_field_deg: 28.2 to 18.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 2 elements and 3
aspheric surfaces. The focal length is 5.7 to 9 mm at f/2.8 to 2.85, with a half field of 28.2 to
18.8 degrees. The table gives 3 positions.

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
| 1 | 5.7 | 2.8 | 28.2 | 29.5287 | 8.89 |
| 2 | 7 | 2.82 | 23.6 | 17.486 | 9.22 |
| 3 | 9 | 2.85 | 18.8 | 5.7525 | 9.71 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.6171 | 2 | 1.49241 / 57.66 | element 1 |
| 2 | 13.542063 | d2 | air | asphere |
| 3 | infinity | 2.488567 | air | stop |
| 4 | -17.671258 | 5.732219 | 1.72342 / 37.95 | element 2, asphere |
| 5 | -6.190489 | 2.742124 | air |  |
| 6 | 71255.859478 | 0 | 1001 / -3.453391 | diffractive layer, asphere |
| 7 | infinity | 1.5 | 1.49241 / 57.66 | plate |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1516737 | 1.385374E-05 | -1.697835E-08 | -5.266036E-09 | 3.782153E-11 |
| 4 | -1.295221 | -1.738955E-03 | 3.489194E-07 | -9.707174E-06 | 4.839873E-07 |
| 6 | -5.665858 | 3.581239E-08 | 6.469152E-11 | 1.291338E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7 | mm | 0.0228 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.89 | mm | 0.05 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.028 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 9.22 | mm | 0.05 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 9 | mm | 0.036 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 9.71 | mm | 0.05 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a layer without thickness and with
  index 1001 at the d line (ultra-high index method), one face of which is an asphere with a tiny
  difference in shape. In the real lens a grating on the flat plate behind it does this.
- The table prints minus signs in front of some indices. They are the hyphens of the layout.
- The table was read by an AI from the text of the patent and traced before it was taken.
