# Zoom lens, 14 elements, 1 to 3.94 mm, f/4.45 to 7.3

- lens: US8837056B2/example-2
- source: US8837056B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.94
- f_number: 4.45 to 7.3
- half_field_deg: 13.79 to 3.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 14 elements
and 3 aspheric surfaces. The focal length is 1 to 3.94 mm at f/4.45 to 7.3, with a half field of
13.79 to 3.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 4.45 | 13.79 | 0.297 | 0.248 | 0.319 | 0.066 | 0.447483 |
| 2 | 2 | 5.46 | 6.89 | 0.542 | 0.112 | 0.271 | 0.114 | 0.643366 |
| 3 | 3.94 | 7.3 | 3.54 | 0.705 | 0.028 | 0.352 | 0.034 | 1.054173 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.467 | 0.026 | 1.8467 / 23.78 | element 1 |
| 2 | 0.979 | 0.107 | 1.497 / 81.61 | element 2 |
| 3 | -2.367 | 0.002 | air |  |
| 4 | 1.089 | 0.048 | 1.4875 / 70.44 | element 3 |
| 5 | 2.365 | d5 | air |  |
| 6 | -3.004 | 0.021 | 1.8042 / 46.5 | element 4 |
| 7 | 0.201 | 0.056 | 1.8467 / 23.78 | element 5 |
| 8 | 0.585 | 0.041 | air |  |
| 9 | -0.388 | 0.019 | 1.8348 / 42.72 | element 6 |
| 10 | -2.194 | d10 | air |  |
| 11 | 1.054 | 0.054 | 1.834 / 37.34 | element 7 |
| 12 | -0.632 | 0.007 | air |  |
| 13 | 0.502 | 0.066 | 1.497 / 81.61 | element 8 |
| 14 | -0.444 | 0.012 | 1.8467 / 23.78 | element 9 |
| 15 | 9.444 | 0.016 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 1.118 | 0.052 | 1.5168 / 64.2 | element 10, asphere |
| 18 | -0.378 | 0.018 | 1.9037 / 31.31 | element 11 |
| 19 | -0.544 | d19 | air |  |
| 20 | -4.322 | 0.016 | 1.5533 / 71.68 | element 12, asphere |
| 21 | 0.268 | 0.076 | air | asphere |
| 22 | 0.428 | 0.091 | 1.6398 / 34.57 | element 13 |
| 23 | -0.337 | 0.016 | 1.883 / 40.8 | element 14 |
| 24 | 9.205 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -2.29517E+00 | -1.96039E+02 | 1.97168E+04 | -6.24609E+05 |
| 20 | 0 | -3.96153E+00 | 0 | 0 | 0 |
| 21 | 0 | -8.42628E+00 | -1.49727E+02 | 8.98228E+03 | -2.43759E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 3.94 | mm | 0.0158 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 3.97597). The
  patent means something else, or the number was misread.
