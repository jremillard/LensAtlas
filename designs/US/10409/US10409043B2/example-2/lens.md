# Zoom lens, 16 elements, 9.3 to 29.1 mm, f/1.8 to 2.9

- lens: US10409043B2/example-2
- source: US10409043B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.3 to 29.1
- f_number: 1.8 to 2.9
- half_field_deg: 42.6 to 15.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus and method for manufacturing variable magnification optical system". It has 16 elements
and 7 aspheric surfaces. The focal length is 9.3 to 29.1 mm at f/1.8 to 2.9, with a half field of
42.6 to 15.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d13 | d26 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 9.3 | 1.8 | 42.6 | 1.2 | 22 | 5.2 | 9.8 |
| 2 | 19.1 | 2.5 | 22.45 | 13.9 | 6.1 | 8.78 | 14.8 |
| 3 | 29.1 | 2.9 | 15.05 | 23.2 | 1.5 | 14.4 | 15.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.101 | 1.6 | 1.94595 / 17.98 | element 1 |
| 2 | 35.955 | 6.34 | 1.804 / 46.6 | element 2 |
| 3 | 238.109 | d3 | air |  |
| 4 | 32230.587 | 0.2 | 1.56093 / 36.64 | element 3, asphere |
| 5 | 92.951 | 1.51 | 1.883 / 40.66 | element 4 |
| 6 | 11.709 | 6.33 | air |  |
| 7 | -61.701 | 1 | 1.72916 / 54.61 | element 5 |
| 8 | 40.995 | 0.94 | air |  |
| 9 | 38.612 | 4.05 | 1.84666 / 23.78 | element 6 |
| 10 | -35.701 | 1 | air |  |
| 11 | -18.79 | 2.4 | 1.68893 / 31.16 | element 7 |
| 12 | -13.145 | 1 | 1.85135 / 40.1 | element 8 |
| 13 | -31.982 | d13 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 22.706 | 3.2 | 1.55332 / 71.68 | element 9, asphere |
| 16 | -58.429 | 0.3 | air | asphere |
| 17 | 46.573 | 5.34 | 1.84666 / 23.78 | element 10 |
| 18 | -12.743 | 0.9 | 1.72825 / 28.38 | element 11 |
| 19 | 35.112 | 1.91 | air |  |
| 20 | -28.666 | 1.21 | 1.80809 / 22.74 | element 12 |
| 21 | 24.685 | 4.43 | 1.49782 / 82.57 | element 13 |
| 22 | -15.272 | 0.5 | air |  |
| 23 | 24.333 | 2.63 | 1.4971 / 81.56 | element 14, asphere |
| 24 | -70 | 1.5 | air | asphere |
| 25 | 43.446 | 0.8 | 1.5168 / 63.88 | element 15 |
| 26 | 15.925 | d26 | air |  |
| 27 | 24.203 | 2.37 | 1.4971 / 81.56 | element 16, asphere |
| 28 | 220.78 | d28 | air |  |
| 29 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 30 | infinity | 1.11 | air |  |
| 31 | infinity | 1.59 | 1.5168 / 63.88 |  |
| 32 | infinity | 0.3 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 63.88 |  |
| 34 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.8118E-05 | -1.64047E-07 | 4.26213E-10 | -5.47014E-13 |
| 13 | 0 | -8.45829E-06 | 2.53106E-08 | -1.622E-09 | 1.06953E-11 |
| 15 | 0 | -8.35604E-06 | 3.00666E-08 | -1.56105E-09 | 0 |
| 16 | 0 | 4.98849E-05 | 4.71546E-08 | 0 | 0 |
| 23 | 0 | -1.4689E-05 | -3.34594E-07 | 0 | 0 |
| 24 | 0 | 3.7721E-07 | -3.15609E-07 | -1.42238E-09 | 1.85664E-11 |
| 27 | 0 | -9.43792E-07 | -4.37993E-08 | 2.66683E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.6 deg, position 1 | 8 | mm | 0.16 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 19.1 | mm | 0.0764 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
