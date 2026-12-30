# Zoom lens, 10 elements, 16.48 to 48.5 mm, f/3.52 to 6.31

- lens: US11966032B2/example-2
- source: US11966032B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 3.52 to 6.31
- half_field_deg: 44 to 15.875
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 10 elements and 5
aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/3.52 to 6.31, with a half field of 44
to 15.875 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.52 | 44 | 24.58 | 5.33 | 3.55 | 9.907135 |
| 2 | 35 | 5.08 | 21.35 | 6.37 | 11.53 | 9.06 | 9.931461 |
| 3 | 48.5 | 6.31 | 15.875 | 2 | 14.97 | 13.53 | 9.921469 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234.3978 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 13.5837 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 12.584 | 4.97 | air | asphere |
| 4 | 19.3856 | 2.47 | 1.92286 / 20.88 | element 3 |
| 5 | 30.2795 | d5 | air |  |
| 6 | 12.262 | 1 | 1.83441 / 37.28 | element 4, asphere |
| 7 | 7.4723 | 3.3 | 1.755 / 52.33 | element 5 |
| 8 | 37.8448 | 1.5 | air |  |
| 9 | infinity | 2.1 | air | stop |
| 10 | 10.8585 | 0.7 | 1.953747 / 32.32 | element 6 |
| 11 | 7.48 | 4 | 1.496997 / 81.61 | element 7 |
| 12 | 48.788 | 1.4 | air |  |
| 13 | -222.1192 | 0.9 | 1.801387 / 45.45 | element 8, asphere |
| 14 | 322.4924 | d14 | air |  |
| 15 | -22.1912 | 1 | 1.801387 / 45.45 | element 9, asphere |
| 16 | 150 | d16 | air | asphere |
| 17 | -140.0701 | 4.15 | 1.953747 / 32.32 | element 10 |
| 18 | -28.8384 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 4.03793E-05 | 7.56897E-08 | -3.47835E-10 | 4.74887E-13 |
| 6 | 0 | -5.40717E-06 | -1.52719E-07 | 3.78212E-09 | -3.33602E-11 |
| 13 | 0 | -1.53164E-04 | 4.41893E-07 | -9.85968E-08 | 2.04214E-09 |
| 15 | 0 | 2.96657E-05 | -2.21789E-07 | 1.10487E-08 | -4.19378E-11 |
| 16 | 0 | 6.42683E-05 | -2.63833E-07 | 5.05296E-09 | -2.2435E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.0 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 9.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 13.7999). The
  patent means something else, or the number was misread.
- Surface 9 is the plane stop. The file had its number, 9, as radius.
