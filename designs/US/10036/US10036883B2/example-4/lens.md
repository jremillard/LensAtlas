# Endoscope zoom objective, 8 elements, 1.43 to 1.67 mm, f/6.1 to 6.9

- lens: US10036883B2/example-4
- source: US10036883B2
- example: Working Example 4, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.43 to 1.67
- f_number: 6.1 to 6.9
- half_field_deg: 71.3 to 49.2
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope magnification optical system
and endoscope". It has 8 elements with spherical surfaces only. The focal length is 1.43 to 1.67 mm
at f/6.1 to 6.9, with a half field of 71.3 to 49.2 degrees. The magnification rises for close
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
| 1 | 1.43 | 6.1 | 71.3 | 14 | 2.079 | 0.496 |
| 2 | 1.67 | 6.9 | 49.2 | 3 | 1.362 | 1.213 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.484 | 1.883 / 40.8 |  |
| 2 | 2.18 | 0.634 | air |  |
| 3 | -2.42 | 0.363 | 1.7725 / 49.6 |  |
| 4 | -6.561 | 0.726 | 1.84666 / 23.8 |  |
| 5 | -3.132 | d5 | air |  |
| 6 | infinity | 0.097 | air | stop |
| 7 | 2.319 | 0.726 | 1.883 / 40.8 |  |
| 8 | 7.116 | 0.804 | air |  |
| 9 | 16.804 | 0.363 | 1.84666 / 23.8 |  |
| 10 | 1.246 | 0.757 | 1.7725 / 49.6 |  |
| 11 | -3.387 | d11 | air |  |
| 12 | -1.384 | 0.484 | 1.816 / 46.6 |  |
| 13 | -1.964 | 0.061 | air |  |
| 14 | 2.802 | 0.726 | 1.84666 / 23.8 |  |
| 15 | 4.195 | 0.852 | air |  |
| 16 | infinity | 0.786 | 1.51407 / 73.4 | plane plate |
| 17 | infinity | 0.363 | 1.51 / 63.0 | plane plate |
| 18 | infinity | 0.074 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.43 | mm | 0.0143 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.67 | mm | 0.0167 | printed | lens table in text.md |
| magnification_1 | magnification | position 1 | -0.094 |  | 0.00282 | printed | Table 4 |
| magnification_2 | magnification | position 2 | -0.414 |  | 0.01242 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves. With them the picture falls on the printed image plane.
- The table prints the image height at the wide-angle end as 42.83 mm. This is a misprint: at the
  telephoto end it is 1.39 mm.
- The patent prints an image height of 1.39 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
