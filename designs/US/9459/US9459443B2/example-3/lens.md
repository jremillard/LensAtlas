# Endoscope objective, 9 elements, 1 to 0.996 mm, f/3.758 to 3.76

- lens: US9459443B2/example-3
- source: US9459443B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.996
- f_number: 3.758 to 3.76
- half_field_deg: 68.4 to 66.15
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 9 elements with spherical surfaces only. The focal length is 1 to 0.996 mm at
f/3.758 to 3.76, with a half field of 68.4 to 66.15 degrees. Two cemented elements move for focusing
on near objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.758 | 68.4 | 19.4 | 0.34913 | 3.02798 |
| 2 | 0.996 | 3.76 | 66.15 | 4.7 | 2.58407 | 0.79304 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6034 | 1.883 / 40.76 |  |
| 2 | 1.6946 | 0.664 | air |  |
| 3 | infinity | 0.0151 | air | field stop or flare stop |
| 4 | infinity | 0.9051 | 1.521 / 65.12 | plane plate |
| 5 | infinity | 0.3017 | air |  |
| 6 | -16.6193 | 0.6034 | 1.883 / 40.76 |  |
| 7 | 3.563 | 1.1341 | air |  |
| 8 | 5.9529 | 0.9049 | 1.53172 / 48.84 |  |
| 9 | -7.521 | d9 | air |  |
| 10 | 2.8889 | 0.778 | 1.497 / 81.54 |  |
| 11 | 2.9891 | d11 | air |  |
| 12 | infinity | 0.1508 | air | stop |
| 13 | 21.2097 | 0.4532 | 1.883 / 40.76 |  |
| 14 | 1.3996 | 0.8955 | 1.80518 / 25.42 |  |
| 15 | 6.6235 | 0.1438 | air |  |
| 16 | 2.4518 | 1.0559 | 1.53172 / 48.84 |  |
| 17 | -3.4187 | 0.1508 | air |  |
| 18 | 3.6407 | 0.9051 | 1.58144 / 40.75 |  |
| 19 | -1.743 | 0.4572 | 1.92286 / 18.90 |  |
| 20 | -91.7614 | 0.6946 | air |  |
| 21 | infinity | 0.0588 | air | field stop or flare stop |
| 22 | infinity | 0.0498 | 1.53 / 56.00 | plane plate |
| 23 | infinity | 5.4425 | 1.72916 / 54.68 | plane plate |
| 24 | infinity | 0.0151 | 1.51 / 64.00 | plane plate |
| 25 | infinity | 0.7542 | 1.61062 / 50.49 | plane plate |
| 26 | infinity | 0.3017 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.996 | mm | 0.00398 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.944 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
