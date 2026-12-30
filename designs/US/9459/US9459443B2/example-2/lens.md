# Endoscope objective, 10 elements, 1 to 1.002 mm, f/3.754 to 3.76

- lens: US9459443B2/example-2
- source: US9459443B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.002
- f_number: 3.754 to 3.76
- half_field_deg: 69.05 to 66.15
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 10 elements with spherical surfaces only. The focal length is 1 to 1.002 mm at
f/3.754 to 3.76, with a half field of 69.05 to 66.15 degrees. Two cemented elements move for
focusing on near objects.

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

| position | focal length | F-number | half field (deg) | object distance | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.754 | 69.05 | 19.4 | 0.46642 | 2.91113 |
| 2 | 1.002 | 3.76 | 66.15 | 4.7 | 1.05683 | 2.32071 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6018 | 1.883 / 40.76 |  |
| 2 | 1.7838 | 0.6623 | air |  |
| 3 | infinity | 0.015 | air | field stop or flare stop |
| 4 | infinity | 0.9027 | 1.521 / 65.12 | plane plate |
| 5 | infinity | 0.3009 | air |  |
| 6 | -5.8632 | 0.4514 | 1.883 / 40.76 |  |
| 7 | 3.0388 | 0.7523 | 1.58144 / 40.75 |  |
| 8 | -262.6157 | d8 | air |  |
| 9 | 3.4555 | 1.0532 | 1.58267 / 46.42 |  |
| 10 | -1.9593 | 0.6018 | 1.816 / 46.62 |  |
| 11 | 188.3682 | d11 | air |  |
| 12 | infinity | 0.1505 | air | stop |
| 13 | 6.6902 | 0.4514 | 1.883 / 40.76 |  |
| 14 | 1.7629 | 0.9027 | 1.80518 / 25.42 |  |
| 15 | 4.8177 | 0.0752 | air |  |
| 16 | 2.6152 | 1.2037 | 1.58144 / 40.75 |  |
| 17 | -4.6255 | 0.1204 | air |  |
| 18 | 3.3881 | 1.2037 | 1.51823 / 58.90 |  |
| 19 | -1.8055 | 0.4514 | 1.92286 / 18.90 |  |
| 20 | -14.9878 | 0.7064 | air |  |
| 21 | infinity | 0.0451 | air |  |
| 22 | infinity | 0.0497 | 1.53 / 56.00 | plane plate |
| 23 | infinity | 5.4285 | 1.72916 / 54.68 | plane plate |
| 24 | infinity | 0.015 | 1.51 / 64.00 | plane plate |
| 25 | infinity | 0.7523 | 1.61062 / 50.49 | plane plate |
| 26 | infinity | 0.3009 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.002 | mm | 0.00401 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.942 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
