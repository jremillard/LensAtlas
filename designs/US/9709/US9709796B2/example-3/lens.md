# Endoscope objective, 4 elements, 0.73 mm, f/5.39

- lens: US9709796B2/example-3
- source: US9709796B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.73
- f_number: 5.39
- half_field_deg: 67.6
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fujifilm from the patent "Objective lens for endoscopes and endoscope". It
has 4 elements with spherical surfaces only. The focal length is 0.73 mm at f/5.39, with a half
field of 67.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 6.7 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2195 | 0.45 | 1.883 / 40.95 |  |
| 2 | 0.7914 | 0.37 | air |  |
| 3 | infinity | 2 | 2.0033 / 28.27 | plane plate |
| 4 | infinity | 0.4236 | air |  |
| 5 | infinity | 0.7 | 1.89286 / 20.36 | plane plate |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.035 | air | stop |
| 8 | infinity | 0.6 | 1.69895 / 30.13 |  |
| 9 | -1.7813 | 0.3 | air |  |
| 10 | 1.5842 | 0.72 | 1.497 / 81.54 |  |
| 11 | -1.1904 | 0.37 | 1.92286 / 18.90 |  |
| 12 | -2.8769 | 0.5111 | air |  |
| 13 | infinity | 1.05 | 1.5592 / 53.92 | plane plate |
| 14 | infinity | 1.15 | 1.5592 / 53.92 | plane plate |
| 15 | infinity | 0.15 | 1.51633 / 64.05 | plane plate |
| 16 | infinity | 0.0429 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.73 | mm | 0.00292 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
