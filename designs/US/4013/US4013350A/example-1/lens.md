# Wide-angle lens, 10 elements, 100 mm, f/2

- lens: US4013350A/example-1
- source: US4013350A
- example: Table I in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 47.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Large aperture
superwide-angle lens". It has 10 elements with spherical surfaces only. The focal length is 100 mm
at f/2, with a half field of 47.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 339.72 | 49.41 | 1.64 / 60.2 | element 1 |
| 2 | 952.881 | 0.49 | air |  |
| 3 | 218.581 | 9.95 | 1.7432 / 49.4 | element 2 |
| 4 | 93.059 | 32.61 | air |  |
| 5 | 162.58 | 8.74 | 1.51821 / 65 | element 3 |
| 6 | 76.282 | 24.31 | air |  |
| 7 | 213.538 | 8.74 | 1.7432 / 49.4 | element 4 |
| 8 | 97.733 | 13.345 | air |  |
| 9 | infinity | 7.28 | 1.5168 / 64.2 | filter |
| 10 | infinity | 13.345 | air |  |
| 11 | 202.478 | 81.34 | 1.7847 / 26.2 | element 5 |
| 12 | -272.635 | 28.77 | air |  |
| 13 | 857.551 | 33.97 | 1.64 / 60.2 | element 6 |
| 14 | -126.036 | 4.85 | 1.84666 / 23.9 | element 7 |
| 15 | 276.629 | 14.56 | air |  |
| 16 | -766.797 | 17.62 | 1.51821 / 65 | element 8 |
| 17 | -124.736 | 0.49 | air |  |
| 18 | 5992.735 | 17.96 | 1.7432 / 49.4 | element 9 |
| 19 | -233.291 | 1.7432 | air |  |
| 20 | 5117.276 | 13.54 | 1.6968 / 55.5 | element 10 |
| 21 | -384.364 | 193.146 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table I in text.md |
| bf | paraxial focus from the last surface |  | 193.146 | mm | 0.8 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filter stands in the space behind surface 8 (the table says so and prints its thickness, not
  its glass or place). Read here as common BK7 glass, 1.5168 / 64.2, in the middle of the printed
  space, which is counted without the filter: then the printed focal lengths of lenses 1 to 7 and of
  the whole lens follow, without the filter they are 3 to 4 percent off.
- The table prints no number for d9; claim 1 has it: 81.34.
- The table was read by an AI from the text of the patent and traced before it was taken.
