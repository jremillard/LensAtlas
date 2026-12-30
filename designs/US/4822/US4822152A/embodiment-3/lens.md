# Zoom lens, 12 elements, 39.5 to 100.8 mm, f/4.5 to 5.8

- lens: US4822152A/embodiment-3
- source: US4822152A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 100.8
- f_number: 4.5 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high-vari-focal ratio zoom lens
system". It has 12 elements with spherical surfaces only. The focal length is 39.5 to 100.8 mm at
f/4.5 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 39.5 | 4.5 | 0.649 | 9.397 | 19.718 | 8.763458 |
| 2 | 60.957 | not given | 6.461 | 7.647 | 10.224 | 27.42467 |
| 3 | 100.8 | 5.8 | 13.086 | 5.53 | 2.222 | 56.17473 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 704.21 | 1.034 | 1.84666 / 23.88 | element 1 |
| 2 | 55.01 | 2.914 | 1.691 / 54.84 | element 2 |
| 3 | 483.967 | 0.048 | air |  |
| 4 | 39.471 | 3.279 | 1.53172 / 48.9 | element 3 |
| 5 | -144.953 | d5 | air |  |
| 6 | -38.351 | 1.142 | 1.7865 / 50 | element 4 |
| 7 | 15.821 | 2.882 | 1.80518 / 25.43 | element 5 |
| 8 | 60.536 | 1.97 | air |  |
| 9 | -41.166 | 1.139 | 1.726 / 53.56 | element 6 |
| 10 | -44.549 | d10 | air |  |
| 11 | infinity | 1.936 | air | stop |
| 12 | 113.494 | 2.601 | 1.66998 / 39.27 | element 7 |
| 13 | -40.273 | 0.08 | air |  |
| 14 | 15.651 | 3.5 | 1.5725 / 57.76 | element 8 |
| 15 | -84.039 | 0.94 | air |  |
| 16 | -43.748 | 1.666 | 1.80518 / 25.43 | element 9 |
| 17 | 17.703 | 2.414 | air |  |
| 18 | 41.785 | 3.31 | 1.56732 / 42.83 | element 10 |
| 19 | -28.109 | d19 | air |  |
| 20 | -36.261 | 3.907 | 1.76182 / 26.52 | element 11 |
| 21 | -19.227 | 3.003 | air |  |
| 22 | -16.57 | 1.196 | 1.7865 / 50 | element 12 |
| 23 | -7206.869 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.685 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 100.8 | mm | 1.75 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives field angles of 63 to 23 degrees for the lens, half fields of about 31.5 to 11.5
  degrees. No number is printed for this example.
- The small table of the variable spaces is printed with rows and columns exchanged: each printed
  row belongs to one space and not to one position. Read as printed, the focal lengths are 55.6 and
  84.7 mm. Embodiment 1 has the same fault.
- The table gives 38.93 and 100.03 mm, 1.4 % and 0.8 % less than printed. The magnification of the
  second and third lens groups at the long end is 0.568, as printed. So the values were kept as
  printed.
- The patent prints no focal length for the middle position.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0019 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
