# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4143945A/example-iii
- source: US4143945A
- example: Example III, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Small retro-focus wide angle
photographic lens system". It has 7 elements with spherical surfaces only. The focal length is 100
mm at f/2.8, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.26 | 4.56 | 1.49782 / 66.8 | element 1 |
| 2 | 87.94 | 5.47 | air |  |
| 3 | 124.03 | 9.44 | 1.6779 / 50.7 | element 2 |
| 4 | 635.67 | 0.35 | air |  |
| 5 | 192.45 | 5.23 | 1.62041 / 60.3 | element 3 |
| 6 | 33.68 | 33.16 | air |  |
| 7 | 91.39 | 24.42 | 1.8044 / 39.6 | element 4 |
| 8 | -156.37 | 12.95 | air |  |
| 9 | -168.91 | 4.21 | 1.84666 / 23.9 | element 5 |
| 10 | 105.22 | 4.88 | air |  |
| 11 | -265.24 | 10.28 | 1.618 / 63.4 | element 6 |
| 12 | -55.36 | 0.88 | air |  |
| 13 | -305.26 | 8.49 | 1.618 / 63.4 | element 7 |
| 14 | -86.84 | 129.259778 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example III in text.md |
| bf | paraxial focus from the last surface of the table |  | 129.28 | mm | 0.517 | printed | lens table of Example III in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
