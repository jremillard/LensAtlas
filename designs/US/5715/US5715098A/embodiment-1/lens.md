# CCD camera lens, telephoto type, 12.24 mm, f/2

- lens: US5715098A/embodiment-1
- source: US5715098A
- example: Table 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.244
- f_number: 2
- half_field_deg: 14.415
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Aerospace Industries, Ltd. from the patent "Lens system for a head
separated type charge coupled device camera". It has 4 elements with spherical surfaces only. The
focal length is 12.244 mm at f/2, with a half field of 14.415 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.415 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.515 | 2.11 | 1.8042 / 46.5 | element 1 |
| 2 | -85.42 | 1.09 | air |  |
| 3 | -11.5041 | 0.7 | 1.64769 / 33.84 | element 2 |
| 4 | 4.259 | 2.14 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 17.147 | 2.55 | 1.7725 / 49.62 | element 3 |
| 7 | -4.988 | 0.7 | 1.80518 / 25.46 | element 4 |
| 8 | -8.218 | 0 | air |  |
| 9 | infinity | 3.46 | 1.5168 / 64.2 | filter |
| 10 | infinity | 5.8938 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.244 | mm | 0.049 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 5.8938 | mm | 0.073464 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index 1.77250 one line too high, beside the iris diaphragm. The text puts the
  diaphragm there (d5 is the space from it to the third group), so the index belongs to the next
  surface. The focal length and image distance then agree to 5 digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
