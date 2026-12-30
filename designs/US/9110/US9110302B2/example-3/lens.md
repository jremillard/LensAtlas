# Endoscope objective, 9 elements, 1.11 to 1.4 mm, f/5.92 to 7.48

- lens: US9110302B2/example-3
- source: US9110302B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.11 to 1.4
- f_number: 5.92 to 7.48
- half_field_deg: 79.925 to 45
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope optical system". It has 9 elements with
spherical surfaces only. The focal length is 1.11 to 1.4 mm at f/5.92 to 7.48, with a half field of
79.925 to 45 degrees. The second group moves for close observation with a higher magnification.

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

| position | focal length | F-number | half field (deg) | object distance | d11 | d14 |
|---|---|---|---|---|---|---|
| 1 | 1.11 | 5.92 | 79.925 | 13.6 | 0.01 | 1.68 |
| 2 | 1.4 | 7.48 | 45 | 2.2 | 1.61 | 0.08 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.883 / 40.76 |  |
| 2 | 1.144 | 0.58 | air |  |
| 3 | infinity | 0.4 | 1.521 / 65.12 | plane plate |
| 4 | infinity | 0.15 | air |  |
| 5 | -3.09 | 1.9 | 1.58144 / 40.75 |  |
| 6 | -2.598 | 0.1 | air |  |
| 7 | 12.217 | 0.7 | 1.58144 / 40.75 |  |
| 8 | -1.073 | 0.3 | 1.92286 / 18.90 |  |
| 9 | -1.786 | 0.1 | air |  |
| 10 | infinity | 0.2 | air | stop |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0.3 | 1.7725 / 49.60 |  |
| 13 | 1.398 | 0.65 | 1.72825 / 28.46 |  |
| 14 | 3.845 | d14 | air |  |
| 15 | infinity | 0.35 | air |  |
| 16 | 7.303 | 1 | 1.83481 / 42.71 |  |
| 17 | -4.3 | 0.05 | air |  |
| 18 | 4.95 | 1.45 | 1.6968 / 55.53 |  |
| 19 | -2.4 | 0.3 | 1.92286 / 18.90 |  |
| 20 | 8.739 | 0.33 | air |  |
| 21 | infinity | 0.4 | 1.523 / 58.59 | plane plate |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.75 | 1.51633 / 64.14 | plane plate |
| 24 | infinity | 0.01 | 1.513 / 64.01 | plane plate |
| 25 | infinity | 0.65 | 1.5051 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.11 | mm | 0.00444 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the object. The object distances here are calculated
  from the table: with them the picture falls on the printed image plane. In parallel light the
  focus lies in front of that plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
