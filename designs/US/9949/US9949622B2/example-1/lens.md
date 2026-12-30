# Endoscope objective, 9 elements, 0.73 mm, f/3.58 to 3.52

- lens: US9949622B2/example-1
- source: US9949622B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.73
- f_number: 3.58 to 3.52
- half_field_deg: 68.15 to 66.88
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope system for generating a composite image
from optical images of different focus". It has 9 elements with spherical surfaces only. The focal
length is 0.73 mm at f/3.58 to 3.52, with a half field of 68.15 to 66.88 degrees. The second group
moves for focusing on near objects. A beam splitter behind the lens (not in the table) sends two
pictures with slightly different focus to one chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 0.73 | 3.58 | 68.15 | 126 | 0.22 | 1.78 |
| 2 | 0.73 | 3.52 | 66.88 | 5.04 | 1.12 | 0.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.44 | 1.883 / 40.76 |  |
| 2 | 1.277 | 0.62 | air |  |
| 3 | infinity | 0.66 | 1.518 / 75.00 | plane plate |
| 4 | infinity | 0.15 | air |  |
| 5 | -3.765 | 0.22 | 1.883 / 40.76 |  |
| 6 | 1.867 | 0.95 | 1.84666 / 23.78 |  |
| 7 | -5.648 | d7 | air |  |
| 8 | 1.479 | 0.44 | 1.48749 / 70.23 |  |
| 9 | 1.634 | d9 | air |  |
| 10 | -3.521 | 0.9 | 1.64769 / 33.79 |  |
| 11 | -0.998 | 0.22 | 1.883 / 40.76 |  |
| 12 | -2.573 | 0.06 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | infinity | 0.93 | 1.48749 / 70.23 |  |
| 15 | -2.659 | 0.06 | air |  |
| 16 | 5.794 | 0.67 | 1.48749 / 70.23 |  |
| 17 | -1.567 | 0.33 | 1.92286 / 18.90 |  |
| 18 | -2.318 | 3.94 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.73 | mm | 0.01095 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.73 | mm | 0.01095 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the object. Both distances are calculated from the
  table, so that the picture falls on the image plane; in parallel light the focus lies in front of
  that plane. The table has only two decimals, so the distance for normal observation is very rough.
- The table was read by an AI from the text of the patent and traced before it was taken.
