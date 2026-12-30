# Zoom projection lens, 7 elements, 113.8 to 79.8 mm

- lens: US4938572A/table-2
- source: US4938572A
- example: Table 2, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 113.8 to 79.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use
in microfilm projection apparatus". It has 7 elements with spherical surfaces only. The focal length
is 113.8 to 79.8 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 113.8 | not given | not given | 2.043 | 2.494 | 92.766 | -15.880183 |
| 2 | 94 | not given | not given | 21.483 | 15.467 | 60.354 | -11.071789 |
| 3 | 79.8 | not given | not given | 33.754 | 30.718 | 32.832 | -8.109515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.179 | 2.2 | 1.834 / 37.34 | element 1 |
| 2 | 29.867 | 4.39 | air |  |
| 3 | 29.577 | 3.5 | 1.7552 / 27.51 | element 2 |
| 4 | 39.156 | d4 | air |  |
| 5 | 29.022 | 6 | 1.6968 / 55.43 | element 3 |
| 6 | 338.915 | 2.41 | air |  |
| 7 | -54.049 | 6.79 | 1.64769 / 33.88 | element 4 |
| 8 | 29.959 | 2 | air |  |
| 9 | 81.06 | 4.95 | 1.6968 / 55.43 | element 5 |
| 10 | -39.251 | d10 | air |  |
| 11 | -50.249 | 4.24 | 1.74077 / 27.76 | element 6 |
| 12 | -36.674 | 7.41 | air |  |
| 13 | -34.029 | 2.87 | 1.56732 / 42.84 | element 7 |
| 14 | -137.546 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 113.8 | mm | 0.455 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 94 | mm | 0.376 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 79.8 | mm | 0.319 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 80.1269). The
  patent means something else, or the number was misread.
- Misprint corrected: the thickness of surface 5 is printed as 4 and taken as 6. As printed, the
  focal length does not follow from the table. A program tried every single wrong digit, lost sign
  and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
