# Camera lens, 7 elements, 100 mm, f/4.08

- lens: US5621575A/embodiment-6
- source: US5621575A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.08
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4.08, with a half field of
37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.95 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.515 | 3.96 | 1.48749 / 70.4 | element 1 |
| 2 | 29.763 | 22.4 | air |  |
| 3 | 48.39 | 11.84 | 1.805 / 39.6 | element 2 |
| 4 | -301.015 | 4.99 | 1.78472 / 25.7 | element 3 |
| 5 | 63.406 | 9.9 | air |  |
| 6 | 122.811 | 22 | 1.7725 / 49.6 | element 4 |
| 7 | -35.829 | 2.66 | 1.58144 / 40.8 | element 5 |
| 8 | 127.535 | 2.62 | air |  |
| 9 | -318.55 | 6.82 | 1.7725 / 49.6 | element 6 |
| 10 | -64.166 | 13.18 | air |  |
| 11 | -29.763 | 3.96 | 1.58144 / 40.8 | element 7 |
| 12 | -53.69 | 60.85 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens.
