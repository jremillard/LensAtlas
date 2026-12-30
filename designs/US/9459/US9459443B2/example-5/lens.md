# Endoscope objective, 8 elements, 1 to 0.984 mm, f/3.735 to 3.73

- lens: US9459443B2/example-5
- source: US9459443B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.984
- f_number: 3.735 to 3.73
- half_field_deg: 66.65 to 68.3
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 8 elements with spherical surfaces only. The focal length is 1 to 0.984 mm at
f/3.735 to 3.73, with a half field of 66.65 to 68.3 degrees. Two cemented elements move for focusing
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
| 1 | 1 | 3.735 | 66.65 | 19.4 | 1.48113 | 0.28799 |
| 2 | 0.984 | 3.73 | 68.3 | 4.6 | 0.63434 | 1.13479 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6019 | 1.883 / 40.76 |  |
| 2 | 1.7554 | 0.697 | air |  |
| 3 | infinity | 0.0451 | air | field stop or flare stop |
| 4 | infinity | 0.9029 | 1.518 / 75.00 | plane plate |
| 5 | infinity | 0.2599 | air |  |
| 6 | -4.5983 | 0.4843 | 1.883 / 40.76 |  |
| 7 | 5.2759 | 0.154 | air |  |
| 8 | 3.2577 | 2.1439 | 1.92286 / 18.90 |  |
| 9 | -45.0144 | d9 | air |  |
| 10 | -1.3809 | 0.6003 | 1.6516 / 58.55 |  |
| 11 | -1.8282 | d11 | air |  |
| 12 | infinity | 0.0451 | air | stop |
| 13 | 4.9232 | 0.9551 | 1.48749 / 70.23 |  |
| 14 | -1.7032 | 0.3762 | 1.883 / 40.76 |  |
| 15 | -2.5955 | 0.0301 | air |  |
| 16 | infinity | 0.0451 | air | field stop or flare stop |
| 17 | 11.1469 | 0.9767 | 1.48749 / 70.23 |  |
| 18 | -1.7938 | 0.4514 | 2.0033 / 28.27 |  |
| 19 | -2.8063 | 0.7162 | air |  |
| 20 | infinity | 0.0451 | air | field stop or flare stop |
| 21 | infinity | 0.0497 | 1.53 / 56.00 | plane plate |
| 22 | infinity | 5.4293 | 1.72916 / 54.68 | plane plate |
| 23 | infinity | 0.015 | 1.51 / 64.00 | plane plate |
| 24 | infinity | 0.7524 | 1.61062 / 50.491 | plane plate |
| 25 | infinity | 0.301 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.984 | mm | 0.00394 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.942 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
