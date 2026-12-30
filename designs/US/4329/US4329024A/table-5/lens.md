# Night vision lens, 10 elements, 161 mm, f/1.15

- lens: US4329024A/table-5
- source: US4329024A
- example: (22), the 5. lens table in text.md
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
| 1 | 272.825 | 10.16 | 1.55671 / 58.65 | element 1 |
| 2 | 1455.915 | 0.5 | air |  |
| 3 | 204.745 | 26.47 | 1.53375 / 55.31 | element 2 |
| 4 | -333.775 | 5.72 | 1.69895 / 30.07 | element 3 |
| 5 | 460.306 | 0.5 | air |  |
| 6 | 160.213 | 22.61 | 1.59181 / 58.3 | element 4 |
| 7 | -759.08 | 5.72 | 1.52944 / 51.68 | element 5 |
| 8 | 172.784 | 144.02 | air |  |
| 9 | 52.744 | 9.91 | 1.55671 / 58.65 | element 6 |
| 10 | -168.109 | 3.56 | 1.69895 / 30.07 | element 7 |
| 11 | -474.36 | 1.22 | air |  |
| 12 | infinity | 1.84 | air | stop |
| 13 | infinity | 3 | 1.54739 / 53.63 | element 8 |
| 14 | infinity | 39.916 | 1.69895 / 30.07 | element 9 |
| 15 | infinity | 2.03 | air |  |
| 16 | -117.528 | 3.05 | 1.80518 / 25.43 | element 10 |
| 17 | 117.528 | 5.987 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 161 | mm | 0.644 | printed | (22), the 5. lens table in text.md |
| bf | paraxial focus from the last surface |  | 5.987 | mm | 0.966 | printed | (22), the 5. lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with a plane surface are the window and the prism that mixes in the picture of a display.
- The stop is given in the text as a distance behind surface R11. It has a row of its own here, so
  the surface numbers behind it are one higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
