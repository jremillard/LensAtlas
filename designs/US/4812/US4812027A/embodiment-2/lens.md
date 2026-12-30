# Photographic lens, 7 elements, 85 mm, f/1.4

- lens: US4812027A/embodiment-2
- source: US4812027A
- example: Embodiment 2 in text.md
- type: photographic lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 85
- f_number: 1.4
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Nikon Corporation from the patent "Gauss type near focus lens". It has 7
elements with spherical surfaces only. The focal length is 85 mm at f/1.4, with a half field of 14
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | object distance | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 85 | 14 | infinity | 28.4636 | 38.6553 |
| 2 | not given | not given | 738.497 | 15.8372 | 51.2848 |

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
| 8 | 24.998 | d8 | air |  |
| 9 | -26.781 | 3 | 1.7552 / 27.64 | element 5 |
| 10 | -330.374 | 2.768 | air |  |
| 11 | -89.408 | 6.6 | 1.84042 / 43.3 | element 6 |
| 12 | -31.263 | 0.2 | air |  |
| 13 | 62.983 | 5 | 1.84042 / 43.3 | element 7 |
| 14 | -841.365 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.6553 | mm | 0.51 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 85.45 mm. The patent prints it without decimals; the printed back
  focus follows exactly.
- Position 2 is the near end of the focusing range. The object distance is not printed there; the
  one given puts the image at the printed distance, 51.2848. The object is then 850 mm from the
  image, and the text says that the lens focuses down to about 0.85 m.
- Stop: the text says that it is between the front and the rear group, which is a variable space.
- The table was read by an AI from the text of the patent and traced before it was taken.
