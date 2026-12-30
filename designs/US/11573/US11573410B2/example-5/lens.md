# Zoom lens, 10 elements, 9.76 to 237.53 mm, f/1.85 to 4.1

- lens: US11573410B2/example-5
- source: US11573410B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.76 to 237.53
- f_number: 1.85 to 4.1
- half_field_deg: 14.7 to 0.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus, image pickup apparatus,
method of correcting change in focal position, and storage medium". It has 10 elements and one
aspheric surface. The focal length is 9.76 to 237.53 mm at f/1.85 to 4.1, with a half field of 14.7
to 0.67 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 9.76 | 1.85 | 14.7 | 2.12 | 60.96 | 23 | 15.69 |
| 2 | 237.53 | 4.1 | 0.665 | 59.27 | 3.81 | 33.51 | 5.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.326 | 3.48 | 1.84715 / 23.8 | element 1 |
| 2 | 63.356 | 11.03 | 1.69725 / 55.5 | element 2 |
| 3 | -1869.373 | 0.73 | air |  |
| 4 | 58.101 | 6.11 | 1.77297 / 49.6 | element 3 |
| 5 | 133.007 | d5 | air |  |
| 6 | 62.038 | 2.02 | 1.8835 / 40.8 | element 4 |
| 7 | 18.143 | 6.66 | air |  |
| 8 | -52.406 | 1.83 | 1.77297 / 49.6 | element 5 |
| 9 | 17.773 | 3.63 | air |  |
| 10 | 24.602 | 3.86 | 1.92337 / 18.9 | element 6 |
| 11 | 57.897 | d11 | air |  |
| 12 | infinity | 4.03 | air | stop |
| 13 | 31.553 | 10.25 | 1.58355 / 59.4 | element 7, asphere |
| 14 | -60.766 | 1.52 | air |  |
| 15 | 42.526 | 2.2 | 1.84715 / 23.8 | element 8 |
| 16 | 25.2 | d16 | air |  |
| 17 | 49.578 | 10.67 | 1.65888 / 50.9 | element 9 |
| 18 | -19.768 | 1.83 | 1.84715 / 23.8 | element 10 |
| 19 | -40.816 | d19 | air |  |
| 20 | infinity | 8.7 | 1.51674 / 64.1 |  |
| 21 | infinity | 7.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -2.33784 | 1.44539E-07 | -2.77612E-09 | 7.66332E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.76 | mm | 0.039 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 237.53 | mm | 0.95 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 238.905). The
  patent means something else, or the number was misread.
