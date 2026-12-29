# Camera lens, 5 elements, 6.84 mm, f/2.84

- lens: US5703726A/example-2
- source: US5703726A
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: 2.84
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Eastman Kodak Company from the patent "Reverse telephoto lens". It has 5 elements
with spherical surfaces only. The focal length is 6.84 mm at f/2.84, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.54 | 1.5 | 1.728 / 50.6 | element 1 |
| 2 | 6.83 | 10.29 | air |  |
| 3 | -13.56 | 3.68 | 1.728 / 50.6 | element 2 |
| 4 | -10.18 | 11.09 | air |  |
| 5 | infinity | 1.74 | air | stop |
| 6 | 5.75 | 2.6 | 1.728 / 50.6 | element 3 |
| 7 | -19.53 | 0.57 | air |  |
| 8 | -8.5 | 1.5 | 1.72595 / 28.3 | element 4 |
| 9 | 5.02 | 0.6 | air |  |
| 10 | 16.14 | 1.86 | 1.64673 / 55.5 | element 5 |
| 11 | -7.6 | 1.05 | air |  |
| 12 | infinity | 3.56 | 1.5443 / 70.2 |  |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 0.76 | 1.53338 / 61.3 |  |
| 15 | infinity | 1.32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
