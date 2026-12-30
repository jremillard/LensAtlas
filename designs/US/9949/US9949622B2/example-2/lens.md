# Endoscope objective, 9 elements, 0.71 mm, f/3.54 to 3.49

- lens: US9949622B2/example-2
- source: US9949622B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.71
- f_number: 3.54 to 3.49
- half_field_deg: 72.485 to 70.88
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope system for generating a composite image
from optical images of different focus". It has 9 elements with spherical surfaces only. The focal
length is 0.71 mm at f/3.54 to 3.49, with a half field of 72.485 to 70.88 degrees. The second group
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
| 1 | 0.71 | 3.54 | 72.485 | 15.2 | 0.21 | 1.32 |
| 2 | 0.71 | 3.49 | 70.88 | 3.77 | 0.75 | 0.78 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.41 | 1.883 / 40.76 |  |
| 2 | 1.148 | 0.52 | air |  |
| 3 | infinity | 0.62 | 1.521 / 65.13 | plane plate |
| 4 | infinity | 0.21 | air |  |
| 5 | -5.04 | 0.21 | 1.883 / 40.76 |  |
| 6 | 1.37 | 0.78 | 1.84666 / 23.78 |  |
| 7 | -10.799 | d7 | air |  |
| 8 | 1.394 | 0.41 | 1.48749 / 70.23 |  |
| 9 | 1.623 | d9 | air |  |
| 10 | -4.845 | 0.83 | 1.64769 / 33.79 |  |
| 11 | -0.94 | 0.21 | 1.883 / 40.76 |  |
| 12 | -2.618 | 0.06 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | infinity | 0.87 | 1.48749 / 70.23 |  |
| 15 | -2.246 | 0.06 | air |  |
| 16 | 5.696 | 0.67 | 1.48749 / 70.23 |  |
| 17 | -1.477 | 0.31 | 1.92286 / 18.90 |  |
| 18 | -2.201 | 3.62 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.71 | mm | 0.01065 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.71 | mm | 0.01065 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index of the plate at surface 3 as 1.00000 with the Abbe number 65.13. That
  is a misprint, since it would be air. Olympus prints 1.52100 / 65.13 for its infrared filter in
  other patents (US9568726B2), and with this index the printed focal lengths of the first group
  (-1.05 mm) and of the whole lens follow; with 1.00000 they are 2 and 5 % off.
- The patent does not print the distance of the object. Both distances are calculated from the
  table, so that the picture falls on the image plane; in parallel light the focus lies in front of
  that plane. The table has only two decimals, so the distance for normal observation is very rough.
- The table was read by an AI from the text of the patent and traced before it was taken.
