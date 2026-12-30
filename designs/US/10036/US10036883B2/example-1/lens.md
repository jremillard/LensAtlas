# Endoscope zoom objective, 8 elements, 1 to 1.24 mm, f/8 to 9

- lens: US10036883B2/example-1
- source: US10036883B2
- example: Working Example 1, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.24
- f_number: 8 to 9
- half_field_deg: 67.7 to 44.8
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope magnification optical system
and endoscope". It has 8 elements with spherical surfaces only. The focal length is 1 to 1.24 mm at
f/8 to 9, with a half field of 67.7 to 44.8 degrees. The magnification rises for close observation
while the second group moves.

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
| 1 | 1 | 8 | 67.7 | 12 | 0.834 | 0.557 |
| 2 | 1.24 | 9 | 44.8 | 2.47 | 0.39 | 1.001 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.357 | 1.883 / 40.8 |  |
| 2 | 1.188 | 0.509 | air |  |
| 3 | 7.048 | 0.357 | 1.72916 / 54.7 |  |
| 4 | 0.785 | 0.357 | 1.84666 / 23.8 |  |
| 5 | 3.039 | d5 | air |  |
| 6 | infinity | 0.072 | air | stop |
| 7 | 1.892 | 0.447 | 1.883 / 40.8 |  |
| 8 | 28.548 | 0.271 | air |  |
| 9 | 13.741 | 0.267 | 1.92286 / 18.9 |  |
| 10 | 1.075 | 0.536 | 1.816 / 46.6 |  |
| 11 | -1.424 | d11 | air |  |
| 12 | -0.866 | 0.267 | 1.816 / 46.6 |  |
| 13 | -2.251 | 0.045 | air |  |
| 14 | -17.329 | 0.442 | 1.84666 / 23.8 |  |
| 15 | -1.982 | 0.558 | air |  |
| 16 | infinity | 0.745 | 1.51407 / 73.4 | plane plate |
| 17 | infinity | 0.267 | 1.51 / 64.0 | plane plate |
| 18 | infinity | 0.07 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.01 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.24 | mm | 0.0124 | printed | lens table in text.md |
| magnification_1 | magnification | position 1 | -0.078 |  | 0.00234 | printed | Table 1 |
| magnification_2 | magnification | position 2 | -0.403 |  | 0.01209 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves. With them the picture falls on the printed image plane.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
