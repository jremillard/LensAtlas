# Camera lens, 9 elements, 11.6 mm, f/7

- lens: US5001510A/embodiment-6
- source: US5001510A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.6
- f_number: 7
- magnification: -0.05122
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking system for TV image". It has 9
elements with spherical surfaces only. The focal length is 11.6 mm at f/7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 206.8 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.57 | 1.51633 / 64.15 | plane plate |
| 2 | infinity | 1.8842 | air |  |
| 3 | 30.102 | 2.6763 | 1.64769 / 33.8 | element 1 |
| 4 | infinity | 0.0669 | air |  |
| 5 | 28.7451 | 1.2043 | 1.6968 / 55.52 | element 2 |
| 6 | 9.5362 | 13.8229 | air |  |
| 7 | 58.2349 | 2.0072 | 1.755 / 52.33 | element 3 |
| 8 | 16.2469 | 4.4493 | air |  |
| 9 | infinity | 1.5991 | 1.72916 / 54.68 | element 4 |
| 10 | 3.5648 | 4.0278 | 1.60342 / 38.01 | element 5 |
| 11 | -28.4373 | 0.3212 | air |  |
| 12 | infinity | 1.5188 | air | stop |
| 13 | -19.2684 | 2.6763 | 1.7495 / 35.27 | element 6 |
| 14 | -7.895 | 1.0437 | 1.80518 / 25.43 | element 7 |
| 15 | 65.5036 | 0.6222 | air |  |
| 16 | infinity | 1.6392 | 1.62041 / 60.27 | element 8 |
| 17 | -11.2156 | 0.0669 | air |  |
| 18 | -67.6787 | 1.9336 | 1.62041 / 60.27 | element 9 |
| 19 | -10.6054 | 0.1338 | air |  |
| 20 | infinity | 1.4719 | air |  |
| 21 | infinity | 5.9079 | air |  |
| 22 | infinity | 9.3669 | 1.51663 / 64.15 | plane plate |
| 23 | infinity | 19.9717 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.6 | mm | 0.0464 | printed | Embodiment 6 in text.md |
| image | distance from the last surface to the image |  | 20 | mm | 0.08 | printed | l_2 of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 20 for the distance from the last surface to the image; the table gives 19.97.
- Misprints corrected: radii 13 and 14 are printed as 19.2684 and 7.8950 without minus signs. Only
  with both negative does the table give the printed focal length and image distance (11.55 and
  19.97 mm; as printed 5.0 and -3.7 mm), and the picture is then sharp to 0.006 mm over the whole
  field.
- Radius 11 is printed with the label "r_1".
- The table was read by an AI from the text of the patent and traced before it was taken.
