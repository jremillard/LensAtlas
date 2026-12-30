# Camera lens, 6 elements, 57.2 mm, f/5.8

- lens: US5001510A/embodiment-1
- source: US5001510A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.2
- f_number: 5.8
- magnification: -0.2896
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking system for TV image". It has 6
elements with spherical surfaces only. The focal length is 57.2 mm at f/5.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 181.7 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 28.7.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.7091 | 1.51633 / 64.15 | plane plate |
| 2 | infinity | 2.9673 | air |  |
| 3 | infinity | 4.1542 | 1.51633 / 64.15 | plane plate |
| 4 | infinity | 7.715 | air |  |
| 5 | 258.0288 | 5.4747 | 1.72 / 43.7 | element 1 |
| 6 | -779.395 | 0.2225 | air |  |
| 7 | 78.8638 | 3.6646 | 1.62041 / 60.27 | element 2 |
| 8 | 23.0753 | 31.1716 | air |  |
| 9 | 42.8258 | 16.0235 | 1.8044 / 39.62 | element 3 |
| 10 | -61.5599 | 0.7567 | air |  |
| 11 | infinity | 3.991 | air | stop |
| 12 | -35.3511 | 2.908 | 1.78472 / 25.71 | element 4 |
| 13 | 51.7811 | 3.0415 | air |  |
| 14 | -39.2398 | 4.362 | 1.62041 / 60.27 | element 5 |
| 15 | -27.3883 | 0.8902 | air |  |
| 16 | 188.8429 | 5.1335 | 1.61272 / 58.75 | element 6 |
| 17 | -45.986 | 19.1392 | air |  |
| 18 | infinity | 2.9673 | 1.51633 / 64.15 | plane plate |
| 19 | infinity | 69.7987 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.2 | mm | 0.229 | printed | Embodiment 1 in text.md |
| image | distance from the last surface to the image |  | 69.8 | mm | 0.28 | printed | l_2 of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 69.8 for the distance from the last surface to the image; the table gives 69.80.
- Misprint corrected: radius 17 is printed as -5.9860 and taken as -45.986, one digit lost. Only so
  do the focal length (7.5 mm as printed), and the image distance follow, both within 0.04 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
