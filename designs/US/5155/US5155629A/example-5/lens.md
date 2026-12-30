# Zoom lens, 8 elements, 8.15 to 23.5 mm, f/2.8 to 5.7

- lens: US5155629A/example-5
- source: US5155629A
- example: Table 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.15 to 23.5
- f_number: 2.8 to 5.7
- half_field_deg: 27.3 to 9.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 8.15 to 23.5 mm at f/2.8 to 5.7, with a half field of
27.3 to 9.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 8.15 | 2.8 | 27.3 | 14.12 | 8.85 | -0.01977137 |
| 2 | 14 | 3.9 | 16.1 | 6.69 | 13.87 | -0.02584655 |
| 3 | 23.5 | 5.7 | 9.7 | 2.5 | 22.03 | -0.03750998 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.573 | 0.8 | 1.83481 / 42.7 | element 1 |
| 2 | 5.811 | 1.81 | air |  |
| 3 | -76.111 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | 14.73 | 0.79 | air |  |
| 5 | 10.242 | 1.45 | 1.80518 / 25.4 | element 3 |
| 6 | 32.51 | d6 | air |  |
| 7 | 12.02 | 1.45 | 1.62299 / 58.1 | element 4 |
| 8 | 32.842 | 0.2 | air |  |
| 9 | 11.33 | 1.44 | 1.651 / 56.1 | element 5 |
| 10 | 26.752 | 0.1 | air |  |
| 11 | 6.993 | 2.58 | 1.65844 / 50.9 | element 6 |
| 12 | -13.637 | 0.8 | 1.71736 / 29.5 | element 7 |
| 13 | 4.38 | 0.41 | air |  |
| 14 | 8.94 | 1.48 | 1.6727 / 32.1 | element 8 |
| 15 | 72.84 | d15 | air |  |
| 16 | infinity | 5 | 1.51633 / 64.1 | plane plate in front of the sensor |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.15 | mm | 0.0326 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 23.5 | mm | 0.094 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 12 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- The last face of the plate (surface 17) is not printed. It is added as a plane; without it the
  focal lengths would be 1.516 times too long. The image then lies at this face within 0.04 mm.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0061 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
