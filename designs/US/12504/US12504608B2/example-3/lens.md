# Zoom lens, 8 elements, 18.45 to 43.1 mm, f/3.6 to 6.44

- lens: US12504608B2/example-3
- source: US12504608B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.45 to 43.1
- f_number: 3.6 to 6.44
- half_field_deg: 33.38 to 17.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
same, and imaging system". It has 8 elements and 3 aspheric surfaces. The focal length is 18.45 to
43.1 mm at f/3.6 to 6.44, with a half field of 33.38 to 17.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 18.45 | 3.6 | 33.38 | 23.51 | 1 | 8.07 | 1.2 |
| 2 | 27.5 | 5.1 | 26.42 | 13.2 | 1.89 | 7.18 | 9.06 |
| 3 | 43.1 | 6.44 | 17.59 | 5.6 | 2.97 | 6.1 | 22.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150.623 | 1.5 | 1.6968 / 55.5 | element 1 |
| 2 | 16.269 | 6.2 | air |  |
| 3 | 20.011 | 1.73 | 1.86966 / 20 | element 2 |
| 4 | 23.35 | d4 | air |  |
| 5 | 70.536 | 1.88 | 1.497 / 81.5 | element 3 |
| 6 | -49.791 | 0.8 | air |  |
| 7 | 12.726 | 3 | 1.43875 / 94.7 | element 4 |
| 8 | -287.059 | 3.11 | air |  |
| 9 | infinity | 2.03 | air | stop |
| 10 | 60.291 | 1.46 | 1.52996 / 55.8 | element 5, asphere |
| 11 | -69.115 | d11 | air |  |
| 12 | -40.276 | 0.69 | 1.84666 / 23.8 | element 6 |
| 13 | 57.069 | d13 | air |  |
| 14 | -92.031 | 1.8 | 1.52996 / 55.8 | element 7, asphere |
| 15 | 125.793 | d15 | air | asphere |
| 16 | -49.501 | 2.2 | 2.001 / 29.1 | element 8 |
| 17 | -30.472 | 14.74 | air |  |
| 18 | infinity | 1.24 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -6.01966E-05 | -3.91592E-07 | -1.70536E-09 | 0 | 0 |
| 14 | 0 | -1.53655E-04 | -8.28544E-07 | -1.38307E-08 | 0 | 0 |
| 15 | 0 | -4.34108E-05 | -6.49568E-07 | 2.61485E-09 | -1.05673E-11 | -9.7696E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.45 | mm | 0.0738 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 16.35 | mm | 0.0654 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 27.5 | mm | 0.11 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.35 | mm | 0.0654 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 43.1 | mm | 0.172 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.35 | mm | 0.0654 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
