# Zoom lens, 16 elements, 82.4 mm, f/4.6

- lens: US8081390B2/example-6
- source: US8081390B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.4
- f_number: 4.6
- half_field_deg: 0.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with the variable magnification optical system and method for manufacturing
variable magnification optical system". It has 16 elements with spherical surfaces only. The focal
length is 82.4 mm at f/4.6, with a half field of 0.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.06 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.8352 | 3.6 | 1.79504 / 28.7 | element 1 |
| 2 | 115.2026 | 9.5 | 1.49782 / 82.6 | element 2 |
| 3 | -252.5673 | 0.2 | air |  |
| 4 | 84.0283 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | 371.7031 | 4.13 | air |  |
| 6 | -266.4667 | 1.8 | 1.83481 / 42.7 | element 4 |
| 7 | 72.9431 | 4 | air |  |
| 8 | -335.3573 | 1.7 | 1.72916 / 54.7 | element 5 |
| 9 | 37.6276 | 5 | 1.7847 / 26.3 | element 6 |
| 10 | -314.5027 | 5.2 | air |  |
| 11 | -64.3696 | 2 | 1.734 / 51.5 | element 7 |
| 12 | 302.4627 | 20.88 | air |  |
| 13 | 77.3663 | 5.5 | 1.60311 / 60.7 | element 8 |
| 14 | -205.5291 | 0.2 | air |  |
| 15 | 174.276 | 5.2 | 1.49782 / 82.6 | element 9 |
| 16 | -54.2264 | 2 | 1.80809 / 22.8 | element 10 |
| 17 | -77.9537 | 1.6 | air |  |
| 18 | infinity | 13.25 | air | stop |
| 19 | -40.0175 | 2.5 | 1.48749 / 70.5 | element 11 |
| 20 | -66.2219 | 48.33 | air |  |
| 21 | 161.3373 | 2.9 | 1.48749 / 70.5 | element 12 |
| 22 | -94.9495 | 0.2 | air |  |
| 23 | 57.8327 | 5.1 | 1.48749 / 70.5 | element 13 |
| 24 | -51.4556 | 1.5 | 1.80518 / 25.4 | element 14 |
| 25 | -132.5543 | 27.63 | air |  |
| 26 | -136.8248 | 4 | 1.80518 / 25.4 | element 15 |
| 27 | -28.2489 | 1.4 | 1.795 / 45.3 | element 16 |
| 28 | 60.3266 | 40.269957 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.4 | mm | 0.33 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41 | mm | 0.164 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 40.27). The
  patent means something else, or the number was misread.
- The space after surface 5, 12, 18, 20, 25 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
