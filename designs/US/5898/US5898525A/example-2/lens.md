# Zoom lens, 11 elements, 7.999 mm

- lens: US5898525A/example-2
- source: US5898525A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.999
- numerical_aperture: 0.14
- half_field_deg: 19.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "Zoom lens with long back focus". It has 11 elements with spherical
surfaces only. The focal length is 7.999 mm, with a half field of 19.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.24. The patent prints the
  numerical aperture, 0.14, and no F-number.
- Half field: 19.418 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.0367 | 1.6 | 1.7847 / 21.6 | element 1 |
| 2 | 31.1162 | 8.6 | 1.62041 / 60.35 | element 2 |
| 3 | -355.678 | 0.1 | air |  |
| 4 | 29.5164 | 5 | 1.6968 / 55.48 | element 3 |
| 5 | 85.558 | 1.14512 | air |  |
| 6 | 135.5811 | 1.2 | 1.834 / 37.35 | element 4 |
| 7 | 9.5568 | 4.94778 | air |  |
| 8 | -58.2538 | 1.5 | 1.58913 / 61.24 | element 5 |
| 9 | 9.2694 | 3.5 | 1.84666 / 23.83 | element 6 |
| 10 | 22.5681 | 26.705 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 23.813 | 4.6 | 1.5168 / 64.2 | element 7 |
| 13 | -8.6049 | 4 | 1.60311 / 60.74 | element 8 |
| 14 | -57.9764 | 12.03693 | air |  |
| 15 | 197.5827 | 4 | 1.5168 / 64.2 | element 9 |
| 16 | -21.3351 | 0.1 | air |  |
| 17 | 26.7109 | 5 | 1.497 / 81.61 | element 10 |
| 18 | -15.0196 | 2.5 | 1.80518 / 25.46 | element 11 |
| 19 | -48.0019 | 19.286122 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.999 | mm | 0.032 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 19.41829 | mm | 0.0777 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 19.2861). The
  patent means something else, or the number was misread.
- The space after surface 5, 7, 10, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
