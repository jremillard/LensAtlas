# Zoom lens, 7 elements, 5.1 to 24.51 mm, f/3.54 to 7.03

- lens: US8587876B2/example-9
- source: US8587876B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 24.51
- f_number: 3.54 to 7.03
- half_field_deg: 39.575 to 9.085
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 7 elements and 8 aspheric surfaces. The focal
length is 5.1 to 24.51 mm at f/3.54 to 7.03, with a half field of 39.58 to 9.085 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.54 | 39.575 | 11.34 | 0.98 | 3.92 |
| 2 | 10.85 | 6.6 | 19.7875 | 6.48 | 15.55 | 1.44 |
| 3 | 24.51 | 7.03 | 9.085 | 0.35 | 33.25 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.43 | 1.07 | 1.73077 / 40.51 | element 1, asphere |
| 2 | 9.46 | 1.79 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 28.785 | 1.76 | 1.92286 / 20.88 | element 2, asphere |
| 6 | -515.445 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.37 | 2.35 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -50.186 | 0.11 | air | asphere |
| 10 | 5.991 | 3.06 | 1.55332 / 71.68 | element 4 |
| 11 | 23.958 | 0.39 | 1.79379 / 31.44 | element 5 |
| 12 | 3.829 | d12 | air |  |
| 13 | 13.268 | 2.84 | 1.4971 / 81.56 | element 6 |
| 14 | -9.095 | d14 | air | asphere |
| 15 | -20 | 0.61 | 1.5311 / 55.91 | element 7, asphere |
| 16 | -20 | 0.35 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.39012E-04 | 1.88729E-05 | -2.01759E-07 |
| 2 | -1.805 | -5.95052E-04 | 2.97371E-05 | 7.28981E-08 |
| 5 | 0 | -6.36678E-06 | 1.87173E-05 | 1.3976E-07 |
| 6 | 0 | 2.45735E-05 | 1.46922E-05 | 3.86559E-07 |
| 8 | 0 | -1.6246E-04 | -7.89415E-07 | 0 |
| 9 | 0 | 3.91294E-04 | 0 | 0 |
| 14 | 0 | 7.41995E-04 | -2.35232E-06 | 0 |
| 15 | 0 | -6.86825E-04 | 1.90452E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.575 deg, position 1 | 3.76 | mm | 0.0752 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 10.85 | mm | 0.0434 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 24.51 | mm | 0.098 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 24.1967). The
  patent means something else, or the number was misread.
