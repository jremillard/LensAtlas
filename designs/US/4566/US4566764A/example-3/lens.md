# Photographic lens, 9 elements, 100 mm, f/2

- lens: US4566764A/example-3
- source: US4566764A
- example: Example 3 in text.md
- type: photographic lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens". It has
9 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of
42.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 12.2 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 301.607 | 13.76 | 1.691 / 54.8 | element 1 |
| 2 | 1212.076 | 0.816 | air |  |
| 3 | 182.18 | 6.531 | 1.64769 / 33.8 | element 2 |
| 4 | 61.267 | 23.251 | air |  |
| 5 | 227.384 | 15.528 | 1.497 / 81.6 | element 3 |
| 6 | 63.042 | 38.787 | air |  |
| 7 | 142.748 | 18.965 | 1.80518 / 25.4 | element 4 |
| 8 | -2384.811 | 19.524 | air |  |
| 9 | 442.244 | 35.571 | 1.8061 / 40.9 | element 5 |
| 10 | -116.353 | 0.816 | air |  |
| 11 | -199.132 | 26.982 | 1.48749 / 70.1 | element 6 |
| 12 | -64.941 | 6.123 | 1.80518 / 25.4 | element 7 |
| 13 | 175.424 | 8.046 | air |  |
| 14 | -370.617 | 12.193 | 1.691 / 54.8 | element 8 |
| 15 | -99.491 | 0.816 | air |  |
| 16 | 653.557 | 15.785 | 1.691 / 54.8 | element 9 |
| 17 | -171.02 | 149.4885 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 149 | mm | 0.6 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the thickness of surface 15 is 0.816, the
  patent text has nothing. The other thin air spaces of the table have the same 0.816, and with it
  the printed focal length and the printed back focus of 149 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
