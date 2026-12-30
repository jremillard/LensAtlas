# Endoscope zoom objective, 8 elements, 1.32 to 1.67 mm, f/7 to 8.5

- lens: US10036883B2/example-3
- source: US10036883B2
- example: Working Example 3, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.32 to 1.67
- f_number: 7 to 8.5
- half_field_deg: 72.3 to 43
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope magnification optical system
and endoscope". It has 8 elements with spherical surfaces only. The focal length is 1.32 to 1.67 mm
at f/7 to 8.5, with a half field of 72.3 to 43 degrees. The magnification rises for close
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
| 1 | 1.32 | 7 | 72.3 | 13 | 0.935 | 0.381 |
| 2 | 1.67 | 8.5 | 43 | 2.36 | 0.055 | 1.261 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.44 | 1.883 / 40.8 |  |
| 2 | 1.766 | 0.627 | air |  |
| 3 | -4.105 | 0.44 | 1.72916 / 54.7 |  |
| 4 | 4.637 | 0.66 | 1.92286 / 18.9 |  |
| 5 | -5.327 | d5 | air |  |
| 6 | infinity | 0.088 | air | stop |
| 7 | 1.481 | 0.55 | 1.883 / 40.8 |  |
| 8 | 1.956 | 0.275 | air |  |
| 9 | 14.462 | 0.33 | 1.92286 / 18.9 |  |
| 10 | 1.04 | 0.66 | 1.883 / 40.8 |  |
| 11 | -2.112 | d11 | air |  |
| 12 | -1.13 | 0.44 | 1.883 / 40.8 |  |
| 13 | -1.923 | 0.057 | air |  |
| 14 | 2.667 | 0.66 | 1.84666 / 23.8 |  |
| 15 | 8.298 | 0.6 | air |  |
| 16 | infinity | 1.32 | 1.51407 / 73.4 | plane plate |
| 17 | infinity | 0.25 | 1.51 / 63.0 | plane plate |
| 18 | infinity | 0.047 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.32 | mm | 0.0132 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.67 | mm | 0.0167 | printed | lens table in text.md |
| magnification_1 | magnification | position 1 | -0.095 |  | 0.00285 | printed | Table 3 |
| magnification_2 | magnification | position 2 | -0.572 |  | 0.01716 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves. With them the picture falls on the printed image plane.
- The patent prints an image height of 1.27 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
