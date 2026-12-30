# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5666233A/example-1
- source: US5666233A
- example: Example 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having a high
zoom ratio". It has 5 elements and 4 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to
9.2, with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 14.962 | 7.4 |
| 2 | 63.2 | 6.5 | 18.85 | 6.788 | 30.8 |
| 3 | 105 | 9.2 | 11.6 | 1.881 | 69.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.795 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 42.131 | 2.2 | air | asphere |
| 3 | 128.261 | 2.5 | 1.72342 / 37.95 | element 2 |
| 4 | 17.008 | 8.9 | 1.58913 / 61.18 | element 3 |
| 5 | -15.623 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -40.211 | 3 | 1.58423 / 30.49 | element 4, asphere |
| 8 | -24.142 | 4.7 | air | asphere |
| 9 | -11.178 | 1.8 | 1.741 / 52.68 | element 5 |
| 10 | -44.202 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.5355E-04 | 2.8713E-07 | -1.1664E-08 | 1.7026E-10 |
| 2 | 0 | -8.7802E-05 | 1.0008E-06 | -1.4221E-08 | 2.4843E-10 |
| 7 | 0 | 4.9248E-05 | 3.5246E-07 | 3.3345E-09 | 0 |
| 8 | 0 | 1.7051E-06 | 5.0487E-08 | -9.0931E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.4 | mm | 0.228 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 63.2 | mm | 0.253 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.8 | mm | 0.3792 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.6 | mm | 0.63 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text prints A_8 of the 8th surface as -0.90931 x 10^9. The minus sign of the exponent
  is lost: 10^-9.
- Look again: at the long end the outermost rays of the full beam miss by up to 2.9 mm, in Examples
  2 and 3 by 0.6 mm at most. An aspheric term of surface 7 or 8 may be misprinted, for example A_8
  of surface 7, which with 10^-9 instead of 10^-8 would make the beam sharp. The text does not prove
  it, so nothing was changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
