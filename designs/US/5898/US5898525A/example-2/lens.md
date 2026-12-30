# Zoom lens, 11 elements, 7.999 to 57.327 mm

- lens: US5898525A/example-2
- source: US5898525A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 7.999 to 57.327
- half_field_deg: not given
- magnification: -0.01652 to -0.099
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "Zoom lens with long back focus". It has 11 elements with spherical
surfaces only. The focal length is 7.999 to 57.327 mm. It is used at a magnification of -0.01652 to
-0.099. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 455 from surface 1.
- Stop: surface 11.
- Aperture: see the table.
- Field: image heights up to 4.25.
- Image plane at the printed distance, the last thickness.

| position | focal length | entrance pupil diameter | magnification | d5 | d7 | d10 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.999 | 2.2408 | -0.01652 | 1.14512 | 4.94778 | 26.705 | 12.03693 | 19.41829 |
| 2 | not given | 4.8409 | -0.03304 | 11.31376 | 5.37363 | 16.11051 | 8.82229 | 22.63293 |
| 3 | 57.327 | 15.1575 | -0.099 | 21.08048 | 9.2343 | 2.48312 | 3.17471 | 28.28051 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.0367 | 1.6 | 1.7847 / 21.6 | element 1 |
| 2 | 31.1162 | 8.6 | 1.62041 / 60.35 | element 2 |
| 3 | -355.678 | 0.1 | air |  |
| 4 | 29.5164 | 5 | 1.6968 / 55.48 | element 3 |
| 5 | 85.558 | d5 | air |  |
| 6 | 135.5811 | 1.2 | 1.834 / 37.35 | element 4 |
| 7 | 9.5568 | d7 | air |  |
| 8 | -58.2538 | 1.5 | 1.58913 / 61.24 | element 5 |
| 9 | 9.2694 | 3.5 | 1.84666 / 23.83 | element 6 |
| 10 | 22.5681 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 23.813 | 4.6 | 1.5168 / 64.2 | element 7 |
| 13 | -8.6049 | 4 | 1.60311 / 60.74 | element 8 |
| 14 | -57.9764 | d14 | air |  |
| 15 | 197.5827 | 4 | 1.5168 / 64.2 | element 9 |
| 16 | -21.3351 | 0.1 | air |  |
| 17 | 26.7109 | 5 | 1.497 / 81.61 | element 10 |
| 18 | -15.0196 | 2.5 | 1.80518 / 25.46 | element 11 |
| 19 | -48.0019 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.999 | mm | 0.032 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 57.327 | mm | 0.229 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints the numerical aperture on the image side, 0.14, 0.14 and 0.12. The
  entrance pupil diameter is calculated from it, the magnification and the object distance.
