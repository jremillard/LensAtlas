# Camera lens, 6 elements, 11.68 mm, f/2.88

- lens: US12748287B2/example-2
- source: US12748287B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.68
- f_number: 2.88
- half_field_deg: 41.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 6 elements and 12 aspheric surfaces. The focal length is 11.68 mm at f/2.88, with a half
field of 41.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.52 | 0.9 | 1.53504 / 55.7 | element 1, asphere |
| 2 | 30.268 | 0.59 | air | asphere |
| 3 | 5.062 | 0.8 | 1.5665 / 37.6 | element 2, asphere |
| 4 | 8.515 | 3.14 | air | asphere |
| 5 | infinity | 1.67 | air | stop |
| 6 | infinity | 1.44 | air | |
| 7 | 11.016 | 2.59 | 1.53504 / 55.7 | element 3, asphere |
| 8 | -21.069 | 2.64 | air | asphere |
| 9 | -3.021 | 0.9 | 1.6707 / 19.3 | element 4, asphere |
| 10 | -5.202 | 0.25 | air | asphere |
| 11 | 88.777 | 2.86 | 1.53504 / 55.7 | element 5, asphere |
| 12 | -7.238 | 0.3 | air | asphere |
| 13 | 3.574 | 1.5 | 1.53504 / 55.7 | element 6, asphere |
| 14 | 3.13 | 5.9 | air | asphere |
| 15 | infinity | 1 | 1.51633 / 64.1 | |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.07674E+01 | 1.10868E-03 | -1.90651E-05 | 1.38389E-07 | -1.18466E-09 |
| 2 | 2.17417E+01 | 3.8118E-04 | 4.64102E-05 | -2.02203E-06 | 1.32034E-08 |
| 3 | 1.07001E-01 | -2.61288E-03 | 1.36038E-04 | -5.27034E-06 | 0 |
| 4 | 2.73336E+00 | -1.14573E-04 | -1.63469E-05 | -7.06508E-08 | -6.10615E-08 |
| 7 | -1.2477E+01 | 7.15943E-04 | -8.23917E-05 | 3.84937E-06 | -2.57148E-07 |
| 8 | -8.79701E+01 | -1.52391E-03 | 1.01237E-05 | 1.40286E-06 | -1.7928E-07 |
| 9 | -3.02436E+00 | -3.94589E-03 | 5.27906E-04 | -2.12493E-05 | 2.95316E-07 |
| 10 | -2.18585E+00 | 6.68795E-04 | 6.56385E-05 | -1.36724E-06 | -5.1707E-09 |
| 11 | 0 | 6.11865E-04 | -8.35283E-06 | -1.53958E-06 | 2.81612E-08 |
| 12 | 0 | 9.63174E-04 | 5.81917E-05 | -3.34797E-06 | 4.91582E-08 |
| 13 | -2.13272E+00 | -3.80277E-04 | -4.28269E-05 | 1.06757E-06 | -7.47656E-09 |
| 14 | -1.59044E+00 | -1.96264E-03 | 2.17006E-05 | -1.48671E-08 | -9.59665E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.68 | mm | 0.0467 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.56 | mm | 0.0302 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent. One term prints
  "-2.61288 -03" without its e.
