# Camera lens, 9 elements, 4.4 mm, f/3.5

- lens: US12429669B2/example-6
- source: US12429669B2
- example: Example 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 3.5
- half_field_deg: 42.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Stereoscopic optical system and image
pickup apparatus having the same". It has 9 elements with spherical surfaces only. The focal length
is 4.4 mm at f/3.5, with a half field of 42.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.519 | 1.5 | 1.55032 / 75.5 | element 1 |
| 2 | 8.751 | 7.75 | air |  |
| 3 | 197.472 | 1.2 | 2.001 / 29.1 | element 2 |
| 4 | 13.163 | 14.07 | air |  |
| 5 | infinity | 9.06 | 1.60311 / 60.6 |  |
| 6 | infinity | 1.09 | air |  |
| 7 | -56.756 | 1.46 | 1.53172 / 48.8 | element 3 |
| 8 | -16.788 | 2 | air |  |
| 9 | -349.205 | 0.5 | 1.8515 / 40.8 | element 4 |
| 10 | 7.979 | 2.37 | 1.72151 / 29.2 | element 5 |
| 11 | -54.383 | 2.05 | air |  |
| 12 | infinity | 2.55 | air | stop |
| 13 | infinity | 10.1 | 1.60311 / 60.6 |  |
| 14 | infinity | 1.11 | air |  |
| 15 | 13.766 | 5.32 | 1.497 / 81.6 | element 6 |
| 16 | -9.495 | 0.8 | 1.804 / 46.5 | element 7 |
| 17 | -15.473 | 0.89 | air |  |
| 18 | 16.235 | 0.8 | 2.001 / 29.1 | element 8 |
| 19 | 7.488 | 4.05 | 1.497 / 81.6 | element 9 |
| 20 | 750.003 | 18.34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 18.34 | mm | 0.0734 | printed | lens table of Example 6 in text.md |
| ih | image height of the chief ray, magnitude | 42.23 deg | 4.85 | mm | 0.097 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 3.19527). The
  patent means something else, or the number was misread.
