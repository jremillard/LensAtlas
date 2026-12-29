# Camera lens, 7 elements, 100 mm, f/4.08

- lens: US5621575A/embodiment-4
- source: US5621575A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.08
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4.08, with a half field of
37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.895 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.61 | 3.91 | 1.51752 / 56.58 | element 1 |
| 2 | 30.374 | 12.14 | air |  |
| 3 | 43.268 | 15.67 | 1.73304 / 54.7 | element 2 |
| 4 | -76.87 | 10.87 | 1.71321 / 43.37 | element 3 |
| 5 | 62.579 | 9.79 | air |  |
| 6 | 100.699 | 20.33 | 1.805 / 38.69 | element 4 |
| 7 | -35.045 | 2.17 | 1.72218 / 28.89 | element 5 |
| 8 | 129.142 | 2.11 | air |  |
| 9 | -979.184 | 7.52 | 1.805 / 47.5 | element 6 |
| 10 | -53.75 | 13.07 | air |  |
| 11 | -32.25 | 3.91 | 1.52 / 51.68 | element 7 |
| 12 | -76.915 | 59.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens.
