# Wide-angle lens, 8 elements, 0.33 mm, f/5

- lens: US11906712B2/example-9
- source: US11906712B2
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.33
- f_number: 5
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system, image pickup
apparatus, and image pickup system". It has 8 elements with spherical surfaces only. The focal
length is 0.33 mm at f/5, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.323 | 0.45 | 1.883 / 40.7 | element 1 |
| 2 | 0.915 | 0.907 | air |  |
| 3 | 81.761 | 0.3 | 1.883 / 40.7 | element 2 |
| 4 | 1.343 | 0.301 | air |  |
| 5 | infinity | 2.099 | 1.883 / 40.7 |  |
| 6 | infinity | 0.05 | air |  |
| 7 | 3.471 | 0.586 | 1.7847 / 25.7 | element 3 |
| 8 | -0.674 | 0.858 | 1.883 / 40.7 | element 4 |
| 9 | -1.953 | 0.05 | air |  |
| 10 | infinity | 0.05 | air | stop |
| 11 | 2.358 | 0.4 | 1.9229 / 18.9 | element 5 |
| 12 | 0.571 | 0.569 | 1.5481 / 45.8 | element 6 |
| 13 | -2.314 | 0.1 | air |  |
| 14 | 6.04 | 0.6 | 1.4387 / 94.9 | element 7 |
| 15 | -0.891 | 0.75 | air |  |
| 16 | -3.871 | 0.4 | 1.9229 / 18.9 | element 8 |
| 17 | -2.786 | 0.05 | air |  |
| 18 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 19 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.33 | mm | 0.006 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 15, 17 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
