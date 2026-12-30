# Camera lens, 4 elements, 100 mm, f/5.6

- lens: US5900994A/table-4
- source: US5900994A
- example: Table 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 18.8
- magnification: -0.165
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/5.6, with a half field of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at a distance of 722.575 from surface 1.
- Stop: 3.69 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.875 | 4.87 | 1.77621 / 49.6 | element 1 |
| 2 | 101.57 | 1.67 | air |  |
| 3 | -99.033 | 6.42 | 1.76168 / 27.5 | element 2 |
| 4 | 44.222 | 7.38 | air |  |
| 5 | 71.793 | 9.75 | 1.80983 / 39.6 | element 3 |
| 6 | -71.793 | 29.96 | air |  |
| 7 | -25.403 | 3.46 | 1.63004 / 35.6 | element 4 |
| 8 | -43.94 | 60.30227 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: radius 7 is printed -2.403 and taken as -25.403. With it the focal length is
  100.006, the first condition 1.661 and the third 1.679, all as printed. The Abbe number behind it
  is printed 3.6 and taken as 35.6, as for the same glass in Tables 5 and 7.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification of the image reading, -0.165, and no object distance. The
  object distance was calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
