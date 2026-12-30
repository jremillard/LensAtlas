# Night vision lens, 10 elements, 100 mm, f/1.15

- lens: US4329024A/table-3
- source: US4329024A
- example: (20), the 3. lens table in text.md
- type: night vision lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.15
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for night vision equipment by Pilkington. A large front group of four elements
stands far in front of a small rear group with a prism that can mix in the light of a display, and
it images on the photocathode of an image tube. The rear element flattens the field. The focal
length is 100 mm at f/1.15, with a half field of 4.5 degrees.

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
| 1 | 188.652 | 6.31 | 1.56384 / 60.8 | element 1 |
| 2 | 645.671 | 0.311 | air |  |
| 3 | 127.144 | 16.441 | 1.56384 / 60.8 | element 2 |
| 4 | -184.426 | 3.553 | 1.6727 / 32.21 | element 3 |
| 5 | 390.435 | 0.311 | air |  |
| 6 | 94.296 | 14.043 | 1.53996 / 59.71 | element 4 |
| 7 | -269.735 | 3.553 | 1.55115 / 49.68 | element 5 |
| 8 | 110.783 | 89.452 | air |  |
| 9 | 31.68 | 6.155 | 1.56384 / 60.8 | element 6 |
| 10 | -81.804 | 2.211 | 1.69895 / 30.07 | element 7 |
| 11 | -198.95 | 0.76 | air |  |
| 12 | infinity | 1.141 | air | stop |
| 13 | infinity | 1.863 | 1.54739 / 53.63 | element 8 |
| 14 | infinity | 19.404 | 1.69895 / 30.07 | element 9 |
| 15 | infinity | 1.261 | air |  |
| 16 | -63.735 | 1.894 | 1.69895 / 30.07 | element 10 |
| 17 | 58.073 | 4.963 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | (20), the 3. lens table in text.md |
| bf | paraxial focus from the last surface |  | 4.963 | mm | 0.6 | printed | (20), the 3. lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with a plane surface are the window and the prism that mixes in the picture of a display.
- The text gives the paraxial entrance pupil, 492 mm behind R1, instead of the stop. The stop is put
  0.76 mm behind surface R11 as in the other tables of the same size; its image is then the entrance
  pupil. It has a row of its own here, so the surface numbers behind it are one higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
