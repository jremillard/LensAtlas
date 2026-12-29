# Camera lens, 10 elements, 100 mm, f/2

- lens: US4009944A/embodiment-1
- source: US4009944A
- example: First example (Table I), in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
retrofocus wide-angle lens". It has 10 elements with spherical surfaces only. The focal length is
100 mm at f/2, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 269.94 | 16.33 | 1.8061 / 40.9 | element 1 |
| 2 | 787.86 | 0.41 | air |  |
| 3 | 103.54 | 6.12 | 1.734 / 51.5 | element 2 |
| 4 | 46.49 | 27.11 | air |  |
| 5 | 147.79 | 4.98 | 1.7859 / 44.1 | element 3 |
| 6 | 48.09 | 15.68 | 1.71736 / 29.5 | element 4 |
| 7 | 123.7 | 0.98 | air |  |
| 8 | 80.02 | 4.82 | 1.7859 / 44.1 | element 5 |
| 9 | 55.52 | 17.72 | air |  |
| 10 | 133.6 | 49.48 | 1.757 / 47.9 | element 6 |
| 11 | -53.07 | 6.12 | 1.54072 / 47.2 | element 7 |
| 12 | -176.35 | 7.47 | air |  |
| 13 | -144.49 | 7.35 | 1.80518 / 25.4 | element 8 |
| 14 | 178.09 | 8.61 | air |  |
| 15 | -457.68 | 14.92 | 1.618 / 63.4 | element 9 |
| 16 | -82.64 | 0.73 | air |  |
| 17 | 571.54 | 19.03 | 1.56873 / 63.1 | element 10 |
| 18 | -123.54 | 161.726631 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of First example (Table I) in text.md |
| bf | paraxial focus from the last surface of the table |  | 161.8 | mm | 0.647 | printed | lens table of First example (Table I) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/2 and a full angle of about 80 degrees for the lenses of this invention,
  not for this table alone.
