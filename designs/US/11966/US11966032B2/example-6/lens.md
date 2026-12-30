# Zoom lens, 11 elements, 16.48 to 48.5 mm, f/3.7 to 6.81

- lens: US11966032B2/example-6
- source: US11966032B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 3.7 to 6.81
- half_field_deg: 42.715 to 16.065
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 11 elements and 5
aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/3.7 to 6.81, with a half field of
42.715 to 16.065 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.7 | 42.715 | 23.9 | 5.3 | 4.41 | 9.553177 |
| 2 | 35 | 5.59 | 21.635 | 6.32 | 9.97 | 12.84 | 9.523015 |
| 3 | 48.5 | 6.81 | 16.065 | 2 | 12.52 | 19.09 | 9.520693 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.8418 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 12.6574 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 10.9951 | 7.05 | air | asphere |
| 4 | 21.4532 | 2.4 | 1.92286 / 20.88 | element 3 |
| 5 | 34.116 | d5 | air |  |
| 6 | 14.6028 | 1 | 1.851348 / 40.1 | element 4, asphere |
| 7 | 9.813 | 3.5 | 1.755 / 52.33 | element 5 |
| 8 | -124.9828 | 1.5 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | 31.613 | 0.7 | 1.953747 / 32.32 | element 6 |
| 11 | 11.23 | 4.5 | 1.496997 / 81.61 | element 7 |
| 12 | -20.4731 | 1.2 | air |  |
| 13 | 34.6235 | 0.9 | 1.801387 / 45.45 | element 8, asphere |
| 14 | 18.4344 | d14 | air |  |
| 15 | -25.6503 | 1 | 1.801387 / 45.45 | element 9, asphere |
| 16 | 390 | d16 | air | asphere |
| 17 | -25.2964 | 1.5 | 1.953747 / 32.32 | element 10 |
| 18 | -32.1124 | 0.64 | air |  |
| 19 | -1068.6691 | 4.2 | 1.910822 / 35.25 | element 11 |
| 20 | -34.4895 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.08194E-05 | 2.92185E-07 | -3.02179E-09 | 9.34877E-12 |
| 6 | 0 | -3.64228E-05 | -1.27201E-07 | 2.00483E-09 | -3.50116E-11 |
| 13 | 0 | -6.42989E-05 | -9.139E-07 | 2.69556E-08 | -7.03374E-10 |
| 15 | 0 | 2.2381E-04 | -8.52167E-06 | 1.38799E-07 | -7.68675E-10 |
| 16 | 0 | 2.33871E-04 | -7.26776E-06 | 1.11301E-07 | -6.25541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.56 | mm | 0.0382 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.715 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.56 | mm | 0.0382 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 9.56 | mm | 0.05 | printed | lens table of Example 6 in text.md |
| ih_3 | image height of the chief ray, magnitude | 16.065 deg, position 3 | 14.2 | mm | 0.284 | printed | table of the example, Ymax, in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- bf_3: the calculated image distance at position 3 is 9.521, not the printed 9.56. Spaces and total
  length fit the printed ones, so this is rounding or a small misprint that was not found.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.