# Zoom lens, 14 elements, 77.9 to 194 mm, f/4.6

- lens: US4865434A/example-1
- source: US4865434A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 77.9 to 194
- f_number: 4.6
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens capable of selecting a focal length
beyond a standard focal length range". It has 14 elements with spherical surfaces only. The focal
length is 77.9 to 194 mm at f/4.6, with a half field of 15.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 77.9 | 4.6 | 15.5 | 0.9 | 31.56 | 80.15912 |
| 2 | 194 | not given | not given | 59.16 | 18.31 | 80.17056 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.15 | 4.51 | 1.7495 / 35.3 | element 1 |
| 2 | 61.42 | 7.7 | 1.60311 / 60.7 | element 2 |
| 3 | 1589.87 | 0.1 | air |  |
| 4 | 105.55 | 5.03 | 1.48749 / 70.2 | element 3 |
| 5 | -461.38 | d5 | air |  |
| 6 | -536.53 | 1.66 | 1.804 / 46.6 | element 4 |
| 7 | 48.27 | 4.81 | air |  |
| 8 | -49.95 | 1.42 | 1.7725 / 49.6 | element 5 |
| 9 | 31.81 | 3.12 | 1.84666 / 23.9 | element 6 |
| 10 | 660.84 | d10 | air |  |
| 11 | infinity | 1.48 | air | stop |
| 12 | 97.5 | 3.56 | 1.6968 / 55.5 | element 7 |
| 13 | -126.56 | 0.12 | air |  |
| 14 | 62.56 | 8.84 | 1.48749 / 70.2 | element 8 |
| 15 | -46.04 | 1.98 | 1.7495 / 35.3 | element 9 |
| 16 | 280.77 | 0.73 | air |  |
| 17 | 26.35 | 2.91 | 1.7552 / 27.5 | element 10 |
| 18 | 22.2 | 4.43 | 1.48749 / 70.2 | element 11 |
| 19 | 46.7 | 28.18 | air |  |
| 20 | 102.32 | 3.53 | 1.53358 / 51.6 | element 12 |
| 21 | -80.99 | 5.53 | air |  |
| 22 | -22.21 | 1.1 | 1.7725 / 49.6 | element 13 |
| 23 | -79.29 | 10.02 | air |  |
| 24 | 143.09 | 8.77 | 1.54739 / 53.6 | element 14 |
| 25 | -70.94 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.9 | mm | 0.312 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 194 | mm | 0.776 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has a third position, f = 342 with F/6.5 and a half field of 3.6 degrees. It is left
  out: its d10 is printed as 45.09 (the page was checked), which gives a focal length of 136. With
  d5 = 76.21 the focal length of 342 needs about 1.3.
