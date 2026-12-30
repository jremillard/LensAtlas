# Camera lens, 11 elements, 1160 mm, f/5.7

- lens: US4468099A/example-5
- source: US4468099A
- example: Example 5 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1160
- f_number: 5.7
- half_field_deg: 1.0685
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto objective". It has 11 elements
with spherical surfaces only. The focal length is 1160 mm at f/5.7, with a half field of 1.0685
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.0685 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | 1.48749 / 70.1 | element 1 |
| 2 | -590.82 | 1.3 | air |  |
| 3 | 955.42 | 25 | 1.497 / 81.6 | element 2 |
| 4 | -472.61 | 17.09 | air |  |
| 5 | -410.14 | 11 | 1.7859 / 44.2 | element 3 |
| 6 | 2337.7 | 9.5 | air |  |
| 7 | 299.67 | 22.5 | 1.497 / 81.6 | element 4 |
| 8 | 2040.02 | 289.47 | air |  |
| 9 | 112.814 | 11.21 | 1.50137 / 56.4 | element 5 |
| 10 | 624.32 | 3.99 | air |  |
| 11 | 337.014 | 4.6 | 1.816 / 46.6 | element 6 |
| 12 | 78.417 | 9.77 | 1.50137 / 56.4 | element 7 |
| 13 | 174.397 | 14.82 | air |  |
| 14 | 228.58 | 3.8 | 1.6134 / 43.8 | element 8 |
| 15 | 82.253 | 9 | 1.5927 / 35.3 | element 9 |
| 16 | 255.557 | 31.77 | air |  |
| 17 | 323.832 | 4.84 | 1.74 / 28.3 | element 10 |
| 18 | -1671.06 | 3.5 | 1.713 / 53.8 | element 11 |
| 19 | 136.9 | 313.9265 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1160 | mm | 4.64 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
