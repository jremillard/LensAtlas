# Camera lens, 6 elements, 100 mm, f/3.5

- lens: US3955883A/table-2
- source: US3955883A
- example: Table 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle photographic lens".
It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half
field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- All lengths are given for a focal length of 100.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 271.127 | 16.59 | 1.6228 / 57 | element 1 |
| 2 | 3970.472 | 0.35 | air |  |
| 3 | 213.933 | 13.45 | 1.62041 / 60.3 | element 2 |
| 4 | 39.169 | 45.74 | air |  |
| 5 | 83.475 | 41.13 | 1.72 / 43.7 | element 3 |
| 6 | -100.352 | 10.56 | air |  |
| 7 | -63.38 | 3.98 | 1.74077 / 27.8 | element 4 |
| 8 | 127.465 | 3.78 | air |  |
| 9 | -256.651 | 7.22 | 1.6228 / 57 | element 5 |
| 10 | -57.049 | 0.35 | air |  |
| 11 | -2112.676 | 7.36 | 1.62041 / 60.3 | element 6 |
| 12 | -93.014 | 130.113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 130.113 | mm | 0.6 | printed | Table 2 in text.md |
| first_two | focal length of the first two lenses |  | -101.729 | mm | 0.3 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The table was read by an AI from the text of the patent and traced before it was taken.
