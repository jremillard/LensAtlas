# Photographic lens, 7 elements, 85 mm, f/1.4

- lens: US4812027A/embodiment-2
- source: US4812027A
- example: Embodiment 2 in text.md
- type: photographic lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.4
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Nikon Corporation from the patent "Gauss type near focus lens". It has 7
elements with spherical surfaces only. The focal length is 85 mm at f/1.4, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.885 | 9.6 | 1.76684 / 46.76 | element 1 |
| 2 | 153.096 | 0.2 | air |  |
| 3 | 65.226 | 5.2 | 1.6935 / 53.76 | element 2 |
| 4 | 117.538 | 0.2 | air |  |
| 5 | 36.619 | 6 | 1.6935 / 53.76 | element 3 |
| 6 | 57.764 | 2.6 | air |  |
| 7 | 94.999 | 3 | 1.7847 / 26.07 | element 4 |
| 8 | 24.998 | 28.4636 | air |  |
| 9 | -26.781 | 3 | 1.7552 / 27.64 | element 5 |
| 10 | -330.374 | 2.768 | air |  |
| 11 | -89.408 | 6.6 | 1.84042 / 43.3 | element 6 |
| 12 | -31.263 | 0.2 | air |  |
| 13 | 62.983 | 5 | 1.84042 / 43.3 | element 7 |
| 14 | -841.365 | 38.6553 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 38.6553 | mm | 0.51 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 85.45 mm. The patent prints it without decimals; the printed back
  focus follows exactly.
- For near objects (0.85 m) the space behind surface 8 shrinks to 15.8372 and the back focus grows
  to 51.2848.
- Stop: the text says that it is between the front and the rear group, which is a variable space.
- The table was read by an AI from the text of the patent and traced before it was taken.
