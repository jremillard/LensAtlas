# Endoscope objective, 9 elements, 1.14 to 1.4 mm, f/6.15 to 7.54

- lens: US9110302B2/example-1
- source: US9110302B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.14 to 1.4
- f_number: 6.15 to 7.54
- half_field_deg: 80.145 to 45.1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope optical system". It has 9 elements with
spherical surfaces only. The focal length is 1.14 to 1.4 mm at f/6.15 to 7.54, with a half field of
80.145 to 45.1 degrees. The second group moves for close observation with a higher magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 1.14 | 6.15 | 80.145 | 12.5 | 0.28 | 1.64 |
| 2 | 1.4 | 7.54 | 45.1 | 2.18 | 1.68 | 0.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.883 / 40.76 |  |
| 2 | 1.132 | 0.8 | air |  |
| 3 | infinity | 0.4 | 1.521 / 65.12 | plane plate |
| 4 | infinity | 0.25 | air |  |
| 5 | -3.398 | 1.7 | 1.58144 / 40.75 |  |
| 6 | -2.28 | 0.3 | air |  |
| 7 | 6.543 | 0.8 | 1.51742 / 52.43 |  |
| 8 | -1.322 | 0.3 | 1.92286 / 18.90 |  |
| 9 | -2.049 | 0.05 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0.03 | air |  |
| 13 | infinity | 0.3 | 1.7725 / 49.60 |  |
| 14 | 1.354 | 0.55 | 1.72825 / 28.46 |  |
| 15 | 3.521 | 0.18 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 4.48 | 1.15 | 1.816 / 46.62 |  |
| 18 | -5.772 | 0.05 | air |  |
| 19 | 4.703 | 1.53 | 1.618 / 63.33 |  |
| 20 | -2.32 | 0.35 | 1.92286 / 18.90 |  |
| 21 | 10.721 | 0.15 | air |  |
| 22 | infinity | 0.4 | 1.523 / 58.59 | plane plate |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 | plane plate |
| 25 | infinity | 0.01 | 1.513 / 64.01 | plane plate |
| 26 | infinity | 0.65 | 1.5051 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.14 | mm | 0.00456 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the object. The object distances here are calculated
  from the table: with them the picture falls on the printed image plane. In parallel light the
  focus lies in front of that plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
