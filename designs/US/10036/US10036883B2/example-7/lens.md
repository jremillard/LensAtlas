# Endoscope zoom objective, 9 elements, 1.39 to 1.79 mm, f/8 to 9.4

- lens: US10036883B2/example-7
- source: US10036883B2
- example: Working Example 7, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.39 to 1.79
- f_number: 8 to 9.4
- half_field_deg: 76.2 to 42.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope magnification optical system
and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1.39 to 1.79 mm
at f/8 to 9.4, with a half field of 76.2 to 42.9 degrees. The magnification rises for close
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

| position | focal length | F-number | half field (deg) | object distance | d5 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1.39 | 8 | 76.2 | 10 | 1.074 | 0.355 |
| 2 | 1.79 | 9.4 | 42.9 | 2.37 | 0.12 | 1.309 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.473 | 1.883 / 40.8 |  |
| 2 | 1.17 | 0.442 | 1.84666 / 23.8 |  |
| 3 | 2.165 | 0.49 | air |  |
| 4 | -2.128 | 0.709 | 1.84666 / 23.8 |  |
| 5 | -2.381 | d5 | air |  |
| 6 | infinity | 0.094 | air | stop |
| 7 | 3.849 | 0.709 | 1.883 / 40.8 |  |
| 8 | -5.045 | 0.059 | air |  |
| 9 | -1.485 | 0.591 | 1.883 / 40.8 |  |
| 10 | -1.416 | 0.236 | air |  |
| 11 | -36.933 | 0.355 | 1.84666 / 23.8 |  |
| 12 | 1.278 | 0.675 | 1.7725 / 49.6 |  |
| 13 | -4.247 | d13 | air |  |
| 14 | -1.415 | 0.473 | 1.816 / 46.6 |  |
| 15 | -2.275 | 0.059 | air |  |
| 16 | 4.14 | 0.709 | 1.84666 / 23.8 |  |
| 17 | 21.595 | 0.62 | air |  |
| 18 | infinity | 1.182 | 1.51407 / 73.4 | plane plate |
| 19 | infinity | 0.355 | 1.51 / 63.0 | plane plate |
| 20 | infinity | 0.052 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.39 | mm | 0.0139 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.79 | mm | 0.0179 | printed | lens table in text.md |
| magnification_1 | magnification | position 1 | -0.124 |  | 0.00372 | printed | Table 7 |
| magnification_2 | magnification | position 2 | -0.575 |  | 0.01725 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves. With them the picture falls on the printed image plane.
- The patent prints an image height of 1.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
