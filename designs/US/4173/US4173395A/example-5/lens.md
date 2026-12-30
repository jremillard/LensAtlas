# Wide-angle lens, 9 elements, 100 mm, f/4

- lens: US4173395A/example-5
- source: US4173395A
- example: Example 5 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle retrofocus lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.27 behind surface 10, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 262.3 | 4.73 | 1.62299 / 58.2 | element 1 |
| 2 | 80.19 | 9.82 | air |  |
| 3 | 204.72 | 10.79 | 1.60311 / 60.7 | element 2 |
| 4 | -473.56 | 7.87 | air |  |
| 5 | 56.65 | 4.29 | 1.67 / 51.6 | element 3 |
| 6 | 35.67 | 12.95 | air |  |
| 7 | -265.7 | 57.68 | 1.6223 / 53.2 | element 4 |
| 8 | -135.19 | 0.18 | air |  |
| 9 | 81.42 | 12.82 | 1.80518 / 25.4 | element 5 |
| 10 | 274.08 | 11.32 | air |  |
| 11 | 553.57 | 5.54 | 1.92286 / 20.9 | element 6 |
| 12 | 82.24 | 4.39 | air |  |
| 13 | -108.55 | 4.46 | 1.804 / 46.6 | element 7 |
| 14 | -64.26 | 0.18 | air |  |
| 15 | -144.48 | 4.46 | 1.64769 / 33.8 | element 8 |
| 16 | 121.51 | 11.43 | 1.726 / 53.4 | element 9 |
| 17 | -77.26 | 141.34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 141.34 | mm | 0.07 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed place of the entrance pupil, 0.654 focal lengths behind surface
  1.
- The patent does not say where the diaphragm is. The entrance pupil is 0.654 focal lengths behind
  surface 1 (EP in the table of coefficients).
- The table was read by an AI from the text of the patent and traced before it was taken.
