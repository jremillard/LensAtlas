# Camera lens, 13 elements, 34.99 mm, f/1.43

- lens: US11536934B2/example-3
- source: US11536934B2
- example: Example 3, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.99
- f_number: 1.43
- half_field_deg: 31.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 13 elements and 3 aspheric surfaces. The focal length is 34.99 mm at f/1.43, with
a half field of 31.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.599 | 1.5 | 1.497 / 81.6 | element 1 |
| 2 | 23.672 | 10.98 | air |  |
| 3 | 111.506 | 1.8 | 1.437 / 95.1 | element 2 |
| 4 | 33.322 | 8.78 | air |  |
| 5 | -93.458 | 2 | 1.80809 / 22.8 | element 3 |
| 6 | 76.2 | 7.84 | 1.88202 / 37.2 | element 4 |
| 7 | -62.833 | 5 | air | asphere |
| 8 | 55.907 | 4.63 | 2.00069 / 25.5 | element 5 |
| 9 | 357.068 | 2 | air |  |
| 10 | 81.457 | 10 | 1.437 / 95.1 | element 6 |
| 11 | -44.693 | 2 | 1.64769 / 33.8 | element 7 |
| 12 | 38.769 | 4 | air |  |
| 13 | 504.887 | 7.66 | 1.55032 / 75.5 | element 8 |
| 14 | -34.964 | 0 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 81.785 | 1.5 | 1.437 / 95.1 | element 9 |
| 17 | 32.826 | 11.44 | air |  |
| 18 | 28.62 | 7.29 | 1.72916 / 54.7 | element 10 |
| 19 | -133.218 | 2 | air |  |
| 20 | 137.45 | 2 | 1.90366 / 31.3 | element 11 |
| 21 | 26.368 | 6.22 | 1.497 / 81.6 | element 12 |
| 22 | -500 | 10.43 | air |  |
| 23 | -26.788 | 1.5 | 1.497 / 81.6 | element 13, asphere |
| 24 | -121.313 | 9 | air | asphere |
| 25 | infinity | 1.6 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.36001E-07 | -2.06434E-10 | -2.27754E-12 | 0 |
| 23 | 0 | -5.16339E-05 | 4.44293E-08 | -2.54784E-11 | -7.78807E-13 |
| 24 | 0 | -1.58598E-05 | 7.37115E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.99 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.06 | mm | 0.0442 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 15, 17, 19 of the patent change with the object distance. The patent
  prints a second value for each of these spaces, but not how far away the object is. The lens is
  given at infinity only.
- For a near object three spaces change: d15 2.00 to 8.25, d17 11.44 to 3.80, d19 2.00 to 3.39. The
  distance of that object is not printed.
