# Wide-angle lens, 9 elements, 100 mm, f/4

- lens: US4173395A/example-3
- source: US4173395A
- example: Example 3 in text.md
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
- Stop: 4.6 behind surface 10, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 337.75 | 4.73 | 1.6228 / 57 | element 1 |
| 2 | 84.69 | 9.82 | air |  |
| 3 | 205.1 | 10.79 | 1.62041 / 60.3 | element 2 |
| 4 | -474.77 | 8.93 | air |  |
| 5 | 60.119 | 4.29 | 1.67003 / 47.3 | element 3 |
| 6 | 37.498 | 12.95 | air |  |
| 7 | -436.1 | 59.36 | 1.60311 / 60.7 | element 4 |
| 8 | -147.118 | 0.18 | air |  |
| 9 | 76.025 | 5.98 | 1.80518 / 25.4 | element 5 |
| 10 | 262.36 | 9.54 | air |  |
| 11 | 2040.42 | 14.82 | 1.80518 / 25.4 | element 6 |
| 12 | 74.47 | 4.39 | air |  |
| 13 | -112.54 | 4.2 | 1.7725 / 49.6 | element 7 |
| 14 | -58.937 | 0.18 | air |  |
| 15 | -152.35 | 4.46 | 1.64769 / 33.8 | element 8 |
| 16 | 68.328 | 11.43 | 1.726 / 53.4 | element 9 |
| 17 | -91.502 | 135.94 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 135.94 | mm | 0.07 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed place of the entrance pupil, 0.651 focal lengths behind surface
  1.
- The patent does not say where the diaphragm is. The entrance pupil is 0.651 focal lengths behind
  surface 1 (EP in the table of coefficients).
- The table was read by an AI from the text of the patent and traced before it was taken.
