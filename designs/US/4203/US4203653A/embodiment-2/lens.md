# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4203653A/embodiment-2
- source: US4203653A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Inverted telephoto type wide angle lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.419 | 0.057 | 1.6228 / 56.9 | element 1 |
| 2 | 0.501 | 0.623 | air |  |
| 3 | 0.901 | 0.118 | 1.62374 / 47 | element 2 |
| 4 | -1.459 | 0.327 | air |  |
| 5 | -0.588 | 0.122 | 1.7552 / 27.5 | element 3 |
| 6 | 1.899 | 0.021 | air |  |
| 7 | -6.261 | 0.087 | 1.713 / 53.9 | element 4 |
| 8 | -0.633 | 0.004 | air |  |
| 9 | -9.913 | 0.073 | 1.77279 / 49.4 | element 5 |
| 10 | -1.11 | 1.309 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.309 | mm | 0.008 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not place it. Only from surface 3 to 5 on does the full field get through the
  lens; the text speaks of a "positive lens just before the diaphragm", which is surface 4 here.
- The patent prints no drawing of this embodiment.
- The printed back focus 1.309 is 0.007 longer than the table gives (1.3022), and the focal length
  is 0.997. A rounded number in the table can make this difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
