# Telephoto lens, 9 elements, 1 mm, f/4

- lens: US6445511B1/embodiment-1
- source: US6445511B1
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., Ltd. from the patent "Inner-focus-type lens". It has 9
elements with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 9.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3836 | 0.05418 | 1.497 / 81.6 | element 1 |
| 2 | -5.4818 | 0.00095 | air |  |
| 3 | 0.2441 | 0.06205 | 1.497 / 81.6 | element 2 |
| 4 | infinity | 0.00668 | air |  |
| 5 | -8.0289 | 0.01397 | 1.65412 / 39.7 | element 3 |
| 6 | 0.4817 | 0.0009 | air |  |
| 7 | 0.1807 | 0.02676 | 1.834 / 37.2 | element 4 |
| 8 | 0.1369 | 0.05243 | air |  |
| 9 | 1.7567 | 0.0243 | 1.80518 / 25.4 | element 5 |
| 10 | -1.004 | 0.02013 | 1.757 / 47.8 | element 6 |
| 11 | 0.3185 | 0.10813 | air |  |
| 12 | infinity | 0.02918 | air | stop |
| 13 | -0.3967 | 0.08341 | 1.74 / 28.3 | element 7 |
| 14 | -0.697 | 0.06825 | air |  |
| 15 | 0.8508 | 0.0296 | 1.8061 / 40.9 | element 8 |
| 16 | 0.3382 | 0.04807 | 1.755 / 52.3 | element 9 |
| 17 | -0.8388 | 0.43423 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces are those for an object at infinity. For an object at 8.5 m the patent prints 0.11663
  and 0.04393 mm behind surfaces 8 and 11.
