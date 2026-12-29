# Zoom lens, 8 elements, 36 to 77.6 mm, f/3.9 to 5.9

- lens: US5539581A/example-2
- source: US5539581A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 3.9 to 5.9
- half_field_deg: 32.2 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corp. from the patent "Zoom lens system". It has 8 elements with spherical
surfaces only. The focal length is 36 to 77.6 mm at f/3.9 to 5.9, with a half field of 32.2 to 15.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 3.9 | 32.2 | 32.0443 | 48.3565 |
| 2 | 50 | not given | not given | 16.586 | 59.2433 |
| 3 | 77.6 | 5.9 | 15.55 | 2.448 | 80.7059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.724 | 1.6 | 1.79668 / 45.4 | element 1 |
| 2 | 20.296 | 7 | air |  |
| 3 | -116.326 | 1.5 | 1.79668 / 45.4 | element 2 |
| 4 | 57.979 | 1.7 | air |  |
| 5 | 37.362 | 3.9 | 1.79504 / 28.6 | element 3 |
| 6 | 10564.59 | d6 | air |  |
| 7 | 30.628 | 2.3 | 1.61272 / 58.5 | element 4 |
| 8 | 140.573 | 0.1 | air |  |
| 9 | 34.587 | 2.3 | 1.6968 / 55.6 | element 5 |
| 10 | 128.595 | 0.1 | air |  |
| 11 | 23.566 | 5 | 1.48749 / 70.4 | element 6 |
| 12 | -64.67 | 5.4 | 1.80384 / 33.9 | element 7 |
| 13 | 16.455 | 5 | air |  |
| 14 | 257.776 | 2.2 | 1.79668 / 45.4 | element 8 |
| 15 | -50.006 | 0 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it immediately in front of the second lens unit. It does not say at what
  distance, so surface 7 next to it is used.
- Stop: the last plane surface is a fixed stop.
