# CCD camera lens, 5.52 mm, f/1.6

- lens: US5715098A/embodiment-2
- source: US5715098A
- example: Table 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5237
- f_number: 1.6
- half_field_deg: 31.655
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Aerospace Industries, Ltd. from the patent "Lens system for a head
separated type charge coupled device camera". It has 6 elements with spherical surfaces only. The
focal length is 5.5237 mm at f/1.6, with a half field of 31.655 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.655 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.41 | 1.3 | 1.48749 / 70.44 | element 1 |
| 2 | 4.635 | 1.26 | air |  |
| 3 | 27.311 | 0.8 | 1.5168 / 64.2 | element 2 |
| 4 | 5.257 | 3.25 | air |  |
| 5 | 12.625 | 2.19 | 1.834 / 37.34 | element 3 |
| 6 | -16.994 | 2.01 | air |  |
| 7 | infinity | 1.91 | air | stop |
| 8 | -16.722 | 0.7 | 1.84666 / 23.78 | element 4 |
| 9 | 10.376 | 0.24 | air |  |
| 10 | 32.133 | 1.94 | 1.62041 / 60.34 | element 5 |
| 11 | -6.825 | 0.1 | air |  |
| 12 | 9.282 | 2.3 | 1.58913 / 61.25 | element 6 |
| 13 | -15.452 | 0 | air |  |
| 14 | infinity | 3.46 | 1.5168 / 64.2 | filter |
| 15 | infinity | 5.7602 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5237 | mm | 0.0221 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 5.7602 | mm | 0.0331422 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the six indexes in the first six lines. They belong to the six lenses in this
  order (surfaces 1, 3, 5, 8, 10, 12); the focal length and image distance then agree to 5 digits.
- The table prints the index 1.84300 with the Abbe number 37.34 for the third lens. The glass with
  37.34 has 1.83400, and only with it the focal length and image distance come out as printed.
- The index of the filter is not printed. 1.51680, the filter glass of the first embodiment, is
  used.
- The table was read by an AI from the text of the patent and traced before it was taken.
