# Photographic lens, 10 elements, 100 mm, f/2.8

- lens: US4291951A/embodiment-3
- source: US4291951A
- example: Embodiment 3 in text.md
- type: photographic lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Canon Kabushiki Kaisha from the patent "Compact type retrofocus lens". It has
10 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.495 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.45 | 20.65 | 1.65844 / 50.9 | element 1 |
| 2 | 845.82 | 0.41 | air |  |
| 3 | 126.3 | 5.71 | 1.68893 / 31.1 | element 2 |
| 4 | 48.283 | 16.18 | air |  |
| 5 | 135.01 | 11.8 | 1.68893 / 31.1 | element 3 |
| 6 | -2725.7 | 4.92 | air |  |
| 7 | -717.11 | 3.67 | 1.7725 / 49.6 | element 4 |
| 8 | 53.367 | 9.91 | air |  |
| 9 | 94.059 | 58.05 | 1.69895 / 30.1 | element 5 |
| 10 | -188.72 | 8.99 | air |  |
| 11 | 878.83 | 3.67 | 1.61484 / 51.2 | element 6 |
| 12 | 123.89 | 14.23 | 1.7725 / 49.6 | element 7 |
| 13 | -87.013 | 4.59 | air |  |
| 14 | -88.33 | 4.08 | 1.80518 / 25.4 | element 8 |
| 15 | 153.87 | 3.84 | air |  |
| 16 | -352.69 | 14.16 | 1.6968 / 55.5 | element 9 |
| 17 | -79.84 | 0.41 | air |  |
| 18 | -502.32 | 13.68 | 1.6968 / 55.5 | element 10 |
| 19 | -130.1 | 154.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 154.5 | mm | 0.6 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the thickness of surface 9 is 58.05, the patent
  text has 59.05. With it the printed back focus and the printed total length of 198.95 follow.
- Stop: the text says that it is in front of the cemented lens. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
