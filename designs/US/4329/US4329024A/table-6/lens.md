# Night vision lens, 10 elements, 161 mm, f/1.15

- lens: US4329024A/table-6
- source: US4329024A
- example: (23), the 6. lens table in text.md
- type: night vision lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 161
- f_number: 1.15
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for night vision equipment by Pilkington. A large front group of four elements
stands far in front of a small rear group with a prism that can mix in the light of a display, and
it images on the photocathode of an image tube. The rear element flattens the field. The focal
length is 161 mm at f/1.15, with a half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 253.352 | 10.16 | 1.55671 / 58.65 | element 1 |
| 2 | 1086.865 | 0.5 | air |  |
| 3 | 201.378 | 26.47 | 1.53996 / 59.71 | element 2 |
| 4 | -746.813 | 5.72 | 1.7495 / 34.95 | element 3 |
| 5 | 489.155 | 0.5 | air |  |
| 6 | 167.019 | 22.61 | 1.60738 / 56.65 | element 4 |
| 7 | -601.153 | 5.72 | 1.62096 / 36.18 | element 5 |
| 8 | 200.507 | 144.02 | air |  |
| 9 | 53.592 | 9.91 | 1.55671 / 58.65 | element 6 |
| 10 | -137.789 | 3.56 | 1.75693 / 31.8 | element 7 |
| 11 | -410.218 | 1.22 | air |  |
| 12 | infinity | 1.84 | air | stop |
| 13 | infinity | 3 | 1.54739 / 53.63 | element 8 |
| 14 | infinity | 39.507 | 1.69895 / 30.07 | element 9 |
| 15 | infinity | 2.03 | air |  |
| 16 | 3034.027 | 3.05 | 1.80518 / 25.43 | element 10 |
| 17 | 56.165 | 3.963 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 161 | mm | 0.644 | printed | (23), the 6. lens table in text.md |
| bf | paraxial focus from the last surface |  | 3.963 | mm | 0.966 | printed | (23), the 6. lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with a plane surface are the window and the prism that mixes in the picture of a display.
- The stop is given in the text as a distance behind surface R11. It has a row of its own here, so
  the surface numbers behind it are one higher.
- The radius of R10 is printed as +137.789. Used here: -137.789. With it the focal length is 160.9
  (printed 161.0) and the paraxial focus 3.94 (printed 3.963); without it 137.5 and 0.03. The
  surface has the minus sign in all other tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
