# Wide-angle lens, 10 elements, 1 mm, f/2.55

- lens: US9645364B2/example-1
- source: US9645364B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.55
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2.55, with a half field
of 92.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9056 | 0.6893 | 1.90366 / 31.31 | element 1 |
| 2 | 3.4423 | 1.3317 | air |  |
| 3 | 9.3427 | 0.2919 | 1.85026 / 32.27 | element 2 |
| 4 | 2.3768 | 1.6216 | air |  |
| 5 | -6.2363 | 0.2957 | 1.618 / 63.33 | element 3 |
| 6 | 4.0503 | 0.8208 | air |  |
| 7 | 13.8774 | 1.4308 | 1.80518 / 25.42 | element 4 |
| 8 | -8.4386 | 0.0358 | air |  |
| 9 | 6.9843 | 1.0685 | 1.8061 / 40.93 | element 5 |
| 10 | -6.9843 | 0.6997 | air |  |
| 11 | -6.2712 | 0.3884 | 1.6968 / 55.53 | element 6 |
| 12 | 257.549 | 0.9061 | air |  |
| 13 | infinity | 0.0358 | air | stop |
| 14 | 9.909 | 1.1139 | 1.437 / 95.1 | element 7 |
| 15 | -1.1923 | 0.5365 | 1.84666 / 23.78 | element 8 |
| 16 | -1.8865 | 0.0715 | air |  |
| 17 | 3.9985 | 1.0109 | 1.84666 / 23.78 | element 9 |
| 18 | 1.6858 | 1.0731 | 1.618 / 63.33 | element 10 |
| 19 | -26.1123 | 0.1788 | air |  |
| 20 | infinity | 0.5365 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.613 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.15 | mm | 0.0086 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
