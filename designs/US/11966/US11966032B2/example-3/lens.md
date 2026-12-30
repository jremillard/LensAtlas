# Zoom lens, 11 elements, 16.48 to 48.5 mm, f/3.62 to 6.6

- lens: US11966032B2/example-3
- source: US11966032B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 3.62 to 6.6
- half_field_deg: 42.985 to 15.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 11 elements and 5
aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/3.62 to 6.6, with a half field of
42.985 to 15.85 degrees. The table gives 3 positions.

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
| 1 | 16.48 | 3.62 | 42.985 | 24.44 | 5.3 | 3.74 | 9.545046 |
| 2 | 35 | 5.37 | 21.385 | 6.57 | 10.52 | 12.01 | 9.526397 |
| 3 | 48.5 | 6.6 | 15.85 | 2.05 | 13.64 | 17.71 | 9.543511 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 415.8197 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 13.9397 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 12.2524 | 5.76 | air | asphere |
| 4 | 23.3129 | 2.5 | 1.92286 / 20.88 | element 3 |
| 5 | 45.37 | d5 | air |  |
| 6 | 14.1993 | 1 | 1.83441 / 37.28 | element 4, asphere |
| 7 | 8.4743 | 3.3 | 1.755 / 52.33 | element 5 |
| 8 | 69.9056 | 1.5 | air |  |
| 9 | infinity | 2.3 | air | stop |
| 10 | 12.4272 | 0.7 | 1.953747 / 32.32 | element 6 |
| 11 | 8.3425 | 4.1 | 1.496997 / 81.61 | element 7 |
| 12 | -66.3702 | 1.2 | air |  |
| 13 | 25.4896 | 0.9 | 1.801387 / 45.45 | element 8, asphere |
| 14 | 13.6978 | d14 | air |  |
| 15 | -29.0995 | 1 | 1.801387 / 45.45 | element 9, asphere |
| 16 | 117.1841 | d16 | air | asphere |
| 17 | -116.7933 | 3.27 | 1.953747 / 32.32 | element 10 |
| 18 | -36.3587 | 0.5 | air |  |
| 19 | 971.6152 | 2 | 1.953747 / 32.32 | element 11 |
| 20 | -167.5953 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.01514E-05 | 7.60272E-08 | -8.33546E-10 | 1.57294E-12 |
| 6 | 0 | -1.19935E-05 | -7.39414E-08 | 1.06814E-09 | -8.74368E-12 |
| 13 | 0 | -9.48763E-05 | -1.20944E-07 | -3.50716E-08 | 7.10609E-10 |
| 15 | 0 | -1.33067E-04 | 2.79113E-06 | -1.66578E-08 | -3.03507E-11 |
| 16 | 0 | -9.59859E-05 | 2.68605E-06 | -2.60631E-08 | 8.2491E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.55 | mm | 0.0382 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.985 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.55 | mm | 0.0382 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 9.55 | mm | 0.0382 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 9 is the plane stop. The file had its number, 9, as radius.
