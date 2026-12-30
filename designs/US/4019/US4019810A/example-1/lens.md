# Camera lens, 8 elements, 100 mm, f/2

- lens: US4019810A/example-1
- source: US4019810A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographic wide angle lens".
It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field
of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.73 | 4.126 | 1.49831 / 65 | element 1 |
| 2 | 68.296 | 30.168 | air |  |
| 3 | -305.836 | 24.273 | 1.6825 / 44.7 | element 2 |
| 4 | -206.318 | 3.71 | air |  |
| 5 | 85.301 | 4.161 | 1.713 / 53.9 | element 3 |
| 6 | 52.914 | 23.683 | air |  |
| 7 | 104.026 | 38.455 | 1.8061 / 40.9 | element 4 |
| 8 | -52.914 | 24.481 | 1.72342 / 38 | element 5 |
| 9 | -196.956 | 17.754 | air |  |
| 10 | -124.352 | 4.161 | 1.84666 / 23.9 | element 6 |
| 11 | 146.676 | 8.461 | air |  |
| 12 | -274.954 | 8.842 | 1.734 / 51.5 | element 7 |
| 13 | -77.738 | 0.347 | air |  |
| 14 | -1074.933 | 9.536 | 1.713 / 53.9 | element 8 |
| 15 | -115.465 | 127.64 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 127.64 | mm | 0.2 | printed | Example 1 in text.md |
| f_a | focal length of lenses L1 to L6 | surfaces 1 to 11 | -169.837 | mm | 0.5 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The description lacks the radii (they were pictures there). The numbers are from claim 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
