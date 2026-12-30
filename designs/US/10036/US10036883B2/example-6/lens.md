# Endoscope zoom objective, 9 elements, 1.12 to 1.49 mm, f/6.8 to 8.3

- lens: US10036883B2/example-6
- source: US10036883B2
- example: Working Example 6, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.12 to 1.49
- f_number: 6.8 to 8.3
- half_field_deg: 77.1 to 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope magnification optical system
and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1.12 to 1.49 mm
at f/6.8 to 8.3, with a half field of 77.1 to 42.1 degrees. The magnification rises for close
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
| 1 | 1.12 | 6.8 | 77.1 | 13 | 1.278 | 0.285 |
| 2 | 1.49 | 8.3 | 42.1 | 2.08 | 0.323 | 1.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.883 / 40.8 |  |
| 2 | 1.954 | 0.456 | air |  |
| 3 | -2.088 | 0.285 | 1.7725 / 49.6 |  |
| 4 | -13.434 | 0.57 | 1.84666 / 23.8 |  |
| 5 | -2.523 | d5 | air |  |
| 6 | infinity | 0.076 | air | stop |
| 7 | 2.348 | 0.57 | 1.883 / 40.8 |  |
| 8 | 4.849 | 0.076 | air |  |
| 9 | -3.303 | 0.475 | 1.883 / 40.8 |  |
| 10 | -1.415 | 0.235 | air |  |
| 11 | -5.113 | 0.285 | 1.84666 / 23.8 |  |
| 12 | 1.197 | 0.539 | 1.7725 / 49.6 |  |
| 13 | -3.003 | d13 | air |  |
| 14 | -1.173 | 0.38 | 1.816 / 46.6 |  |
| 15 | -1.566 | 0.048 | air |  |
| 16 | 2.477 | 0.57 | 1.84666 / 23.8 |  |
| 17 | 4.201 | 0.5 | air |  |
| 18 | infinity | 0.84 | 1.51407 / 73.4 | plane plate |
| 19 | infinity | 0.283 | 1.51 / 63.0 | plane plate |
| 20 | infinity | 0.065 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.12 | mm | 0.0112 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.49 | mm | 0.0149 | printed | lens table in text.md |
| magnification_1 | magnification | position 1 | -0.08 |  | 0.0024 | printed | Table 6 |
| magnification_2 | magnification | position 2 | -0.55 |  | 0.0165 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves. With them the picture falls on the printed image plane.
- The patent prints an image height of 1.12 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
