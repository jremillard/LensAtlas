# Endoscope zoom objective, 8 elements, 0.99 to 1.28 mm, f/7 to 8.1

- lens: US10036883B2/example-2
- source: US10036883B2
- example: Working Example 2, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.99 to 1.28
- f_number: 7 to 8.1
- half_field_deg: 71.4 to 43.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope magnification optical system
and endoscope". It has 8 elements with spherical surfaces only. The focal length is 0.99 to 1.28 mm
at f/7 to 8.1, with a half field of 71.4 to 43.9 degrees. The magnification rises for close
observation while the second group moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d11 |
|---|---|---|---|---|---|---|
| 1 | 0.99 | 7 | 71.4 | 14.9 | 0.83 | 0.261 |
| 2 | 1.28 | 8.1 | 43.9 | 2.56 | 0.28 | 0.811 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.348 | 1.883 / 40.8 |  |
| 2 | 1.119 | 0.657 | air |  |
| 3 | infinity | 0.348 | 1.72916 / 54.7 |  |
| 4 | 0.804 | 0.278 | 1.84666 / 23.8 |  |
| 5 | 9.45 | d5 | air |  |
| 6 | infinity | 0.075 | air | stop |
| 7 | 1.433 | 0.435 | 1.883 / 40.8 |  |
| 8 | 4.916 | 0.212 | air |  |
| 9 | infinity | 0.261 | 1.92286 / 18.9 |  |
| 10 | 0.854 | 0.565 | 1.816 / 46.6 |  |
| 11 | -1.519 | d11 | air |  |
| 12 | -0.871 | 0.261 | 1.816 / 46.6 |  |
| 13 | -1.875 | 0.044 | air |  |
| 14 | infinity | 0.443 | 1.84666 / 23.8 |  |
| 15 | -2.22 | 0.97 | air |  |
| 16 | infinity | 0.87 | 1.51407 / 73.4 | plane plate |
| 17 | infinity | 0.227 | 1.51 / 63.0 | plane plate |
| 18 | infinity | 0.027 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.99 | mm | 0.0099 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.28 | mm | 0.0128 | printed | lens table in text.md |
| magnification_1 | magnification | position 1 | -0.062 |  | 0.00186 | printed | Table 2 |
| magnification_2 | magnification | position 2 | -0.408 |  | 0.01224 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves. With them the picture falls on the printed image plane.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
