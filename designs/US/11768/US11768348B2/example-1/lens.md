# Zoom lens, 22 elements, 8 mm, f/1.9

- lens: US11768348B2/example-1
- source: US11768348B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 1.9
- half_field_deg: 34.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
22 elements with spherical surfaces only. The focal length is 8 mm at f/1.9, with a half field of
34.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 23 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -162.40263 | 2.2 | 1.78 / 35 | element 1 |
| 2 | 84.92244 | 1.17956 | air |  |
| 3 | 88.24163 | 7.41675 | 1.43387 / 95.1 | element 2 |
| 4 | 335.76141 | 0.2 | air |  |
| 5 | 162.31038 | 12.74039 | 1.43387 / 95.1 | element 3 |
| 6 | -95.73216 | 7.63816 | air |  |
| 7 | 153.60089 | 5.74687 | 1.43387 / 95.1 | element 4 |
| 8 | -587.53678 | 0.15 | air |  |
| 9 | 99.60615 | 7.75841 | 1.43387 / 95.1 | element 5 |
| 10 | -305.19834 | 0.15 | air |  |
| 11 | 55.32476 | 4.77294 | 1.76385 / 48.49 | element 6 |
| 12 | 108.02287 | 0.79 | air |  |
| 13 | 68.96484 | 0.9 | 1.882997 / 40.76 | element 7 |
| 14 | 13.39106 | 4.69706 | air |  |
| 15 | -66.60538 | 6.78047 | 1.808095 / 22.76 | element 8 |
| 16 | -11.97242 | 0.7 | 1.882997 / 40.76 | element 9 |
| 17 | 47.56807 | 0.2 | air |  |
| 18 | 25.39273 | 2.78394 | 1.78 / 35 | element 10 |
| 19 | 80.56031 | 45.29 | air |  |
| 20 | -27.49269 | 0.7 | 1.75 / 38.7 | element 11 |
| 21 | 24.62014 | 3.06303 | 1.84649 / 23.9 | element 12 |
| 22 | 168.63733 | 6.52 | air |  |
| 23 | infinity | 2.28825 | air | stop |
| 24 | -74.6702 | 3.06933 | 1.638539 / 55.38 | element 13 |
| 25 | -30.4487 | 0.15 | air |  |
| 26 | 358.69949 | 2.26245 | 1.518229 / 58.9 | element 14 |
| 27 | -152.97822 | 0.08283 | air |  |
| 28 | 45.03467 | 6.84723 | 1.517417 / 52.43 | element 15 |
| 29 | -31.73498 | 0.9 | 1.75 / 38.7 | element 16 |
| 30 | -113.4865 | 40.45 | air |  |
| 31 | 216.26991 | 2.92004 | 1.496999 / 81.54 | element 17 |
| 32 | -88.02005 | 3.39672 | air |  |
| 33 | 74.51748 | 1.4 | 1.78 / 35 | element 18 |
| 34 | 20.98634 | 5.97147 | 1.48749 / 70.23 | element 19 |
| 35 | 114.08808 | -0.01752 | air |  |
| 36 | 45.4639 | 8.65126 | 1.50127 / 56.5 | element 20 |
| 37 | -20.93765 | 1.4 | 1.834807 / 42.71 | element 21 |
| 38 | -228.69944 | 0.14662 | air |  |
| 39 | 117.08763 | 6.17237 | 1.50127 / 56.5 | element 22 |
| 40 | -28.40603 | 4 | air |  |
| 41 | infinity | 33 | 1.60859 / 46.44 |  |
| 42 | infinity | 13.2 | 1.51633 / 64.14 |  |
| 43 | infinity | 7.34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.34 | mm | 0.0294 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 7.29527). The
  patent means something else, or the number was misread.
- The space after surface 12, 19, 22, 30 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
