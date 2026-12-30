# Camera lens, 9 elements, 6.058 mm, f/1.84

- lens: US9720209B2/example-1
- source: US9720209B2
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.058
- f_number: 1.84
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 6.058 mm at f/1.84, with a half field of
35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.40306 | 3.26 | 1.5168 / 64.2 | element 1 |
| 2 | 63.05897 | 0.1 | air |  |
| 3 | 14.60638 | 3.05 | 1.717 / 47.93 | element 2 |
| 4 | 6.13344 | 3.02 | air |  |
| 5 | infinity | 0.96 | 1.71299 / 53.87 | element 3 |
| 6 | 7.03931 | 6.19 | air |  |
| 7 | 17.01929 | 3 | 1.79952 / 42.22 | element 4 |
| 8 | -41.00492 | 5.57 | air |  |
| 9 | infinity | 2.21 | air | stop |
| 10 | -56.84401 | 2.34 | 1.52249 / 59.83 | element 5 |
| 11 | -14.49878 | 0.1 | air |  |
| 12 | 60.92479 | 2.98 | 1.497 / 81.54 | element 6 |
| 13 | -7.135 | 0.81 | 1.78472 / 25.68 | element 7 |
| 14 | -17.42915 | 0.1 | air |  |
| 15 | 14.2705 | 2.88 | 1.71299 / 53.87 | element 8 |
| 16 | -33.475 | 0.85 | 1.76182 / 26.52 | element 9 |
| 17 | infinity | 2 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 7.503 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.058 | mm | 0.0242 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.761 | mm | 0.039 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 10.244). The
  patent means something else, or the number was misread.
