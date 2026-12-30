# Zoom lens, 2 elements, 4.55 to 10 mm, f/2.8 to 3.18

- lens: US6094314A/example-1
- source: US6094314A
- example: Example 1 in text.md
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
| 1 | 4.55 | 2.8 | 33.9 | 44.3759 | 5.9391 | 9.69 |
| 2 | 7 | 2.97 | 23.6 | 23.9531 | 7.809 | 9.69 |
| 3 | 10 | 3.18 | 17 | 12.5747 | 10.1 | 9.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -206.252692 | 2 | 1.49241 / 57.66 | element 1 |
| 2 | 11.246203 | d2 | air | asphere |
| 3 | infinity | 1.631023 | air | stop |
| 4 | -51.639923 | 6.743478 | 1.49241 / 57.66 | element 2, asphere |
| 5 | -6.438854 | d5 | air |  |
| 6 | 78410.607965 | 0 | 1001 / -3.453391 | diffractive layer, asphere |
| 7 | infinity | 1.5 | 1.49241 / 57.66 | plate |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3432433 | -7.083788E-06 | -7.321164E-07 | 4.050794E-09 | -1.706982E-11 |
| 4 | 18.93336 | -1.066922E-03 | -2.108772E-05 | -1.079715E-06 | -2.359874E-08 |
| 6 | 63.47584 | -3.276781E-08 | -4.214695E-09 | 3.071964E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.69 | mm | 0.05 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 7 | mm | 0.028 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 9.69 | mm | 0.05 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 9.69 | mm | 0.05 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a layer without thickness and with
  index 1001 at the d line (ultra-high index method), one face of which is an asphere with a tiny
  difference in shape. In the real lens a grating on the flat plate behind it does this.
- The table was read by an AI from the text of the patent and traced before it was taken.
