# Endoscope zoom objective, 8 elements, 1.06 to 1.44 mm, f/5.6 to 7

- lens: US10036883B2/example-5
- source: US10036883B2
- example: Working Example 5, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.06 to 1.44
- f_number: 5.6 to 7
- half_field_deg: 71.6 to 40.6
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope magnification optical system
and endoscope". It has 8 elements with spherical surfaces only. The focal length is 1.06 to 1.44 mm
at f/5.6 to 7, with a half field of 71.6 to 40.6 degrees. The magnification rises for close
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
| 1 | 1.06 | 5.6 | 71.6 | 9.99 | 1.778 | 0.537 |
| 2 | 1.44 | 7 | 40.6 | 1.93 | 0.868 | 1.447 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.364 | 1.883 / 40.8 |  |
| 2 | 1.584 | 0.552 | air |  |
| 3 | -2.222 | 0.273 | 1.7725 / 49.6 |  |
| 4 | 10.497 | 0.546 | 1.84666 / 23.8 |  |
| 5 | -2.655 | d5 | air |  |
| 6 | infinity | 0.073 | air | stop |
| 7 | 1.256 | 0.546 | 1.883 / 40.8 |  |
| 8 | 1.344 | 0.25 | air |  |
| 9 | 2.564 | 0.273 | 1.92286 / 18.9 |  |
| 10 | 1.036 | 0.446 | 1.72916 / 54.7 |  |
| 11 | -2.46 | d11 | air |  |
| 12 | -1.018 | 0.364 | 1.816 / 46.6 |  |
| 13 | -1.438 | 0.187 | air |  |
| 14 | 2.319 | 0.546 | 1.84666 / 23.8 |  |
| 15 | 4.873 | 0.444 | air |  |
| 16 | infinity | 0.81 | 1.51407 / 73.4 | plane plate |
| 17 | infinity | 0.346 | 1.51 / 63.0 | plane plate |
| 18 | infinity | 0.065 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.06 | mm | 0.0106 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.44 | mm | 0.0144 | printed | lens table in text.md |
| magnification_1 | magnification | position 1 | -0.096 |  | 0.00288 | printed | Table 5 |
| magnification_2 | magnification | position 2 | -0.539 |  | 0.01617 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves. With them the picture falls on the printed image plane.
- The patent prints an image height of 1.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
