# Zoom lens, 15 elements, 29.002 mm, f/3.91

- lens: US6324018B1/embodiment-2
- source: US6324018B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.002
- f_number: 3.91
- half_field_deg: 38.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 29.002 mm at f/3.91, with a half field of 38.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.587 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 65.473 | 8.25 | 1.48719 / 70.23 | element 2 |
| 3 | -194.182 | 0.2 | air |  |
| 4 | 42.496 | 4.4 | 1.48749 / 70.23 | element 3 |
| 5 | 139.853 | 0.94 | air |  |
| 6 | 97.585 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 16.151 | 5.406 | air |  |
| 8 | -39.258 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 59.968 | 0.2 | air |  |
| 10 | 33.6 | 3.7 | 1.84666 / 23.78 | element 6 |
| 11 | -56.981 | 1.2 | air |  |
| 12 | -27.687 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -120.737 | 22.844 | air |  |
| 14 | infinity | 0.65 | air | stop |
| 15 | 55.047 | 2.8 | 1.497 / 81.54 | element 8 |
| 16 | -64.602 | 0.2 | air |  |
| 17 | 49.938 | 2.1 | 1.56384 / 60.67 | element 9 |
| 18 | -376.12 | 1.607 | air |  |
| 19 | -38.597 | 1.25 | 1.84666 / 23.78 | element 10 |
| 20 | -119.336 | 7.303 | air |  |
| 21 | 32.812 | 4.169 | 1.48749 / 70.23 | element 11 |
| 22 | -161.383 | 8.472 | air |  |
| 23 | 34.934 | 1.65 | 1.72916 / 54.68 | element 12 |
| 24 | 23.81 | 2.045 | air |  |
| 25 | 66.58 | 3.7 | 1.51823 / 58.9 | element 13 |
| 26 | -44.222 | 0.15 | air |  |
| 27 | 38.744 | 5 | 1.54814 / 45.79 | element 14 |
| 28 | -45.77 | 0.969 | air |  |
| 29 | -26.66 | 1.5 | 1.8044 / 39.59 | element 15 |
| 30 | 73.848 | 36.545565 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.002 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.191 | mm | 0.149 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 36.5456). The
  patent means something else, or the number was misread.
- The space after surface 5, 13, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
