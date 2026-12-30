# Zoom lens, 9 elements, 5.52 to 15.91 mm, f/2.78 to 4.22

- lens: USRE40582E/example-6
- source: USRE40582E
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.52 to 15.91
- f_number: 2.78 to 4.22
- half_field_deg: 31.6 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 5.52 to 15.91 mm at f/2.78 to 4.22, with a half field of 31.6
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.52 | 2.78 | 31.6 | 0.684 | 8.425 | 5.375 | 1.927 | 5.076137 |
| 2 | 9.54 | 3.39 | 19.6 | 4.781 | 4.327 | 3.214 | 3.5 | 5.658532 |
| 3 | 15.91 | 4.22 | 12.05 | 7.816 | 1.3 | 0.936 | 3.547 | 7.878559 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1384 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 12.8515 | 5.173 | 1.60311 / 60.64 | element 2 |
| 3 | 229.0114 | d3 | air |  |
| 4 | 41.3044 | 0.783 | 1.6516 / 58.55 | element 3 |
| 5 | 5.1749 | 3.535 | air |  |
| 6 | -33.2963 | 0.7 | 1.56384 / 60.67 | element 4 |
| 7 | 20.7633 | 0 | air |  |
| 8 | 8.2198 | 1.76 | 1.80518 / 25.42 | element 5 |
| 9 | 13.1948 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 12.3402 | 3.698 | 1.6779 / 55.34 | element 6, asphere |
| 12 | -11.8524 | 0.858 | air |  |
| 13 | 11.4834 | 2.355 | 1.60311 / 60.64 | element 7 |
| 14 | -18.6404 | 0.13 | air |  |
| 15 | 48.4996 | 0.7 | 1.84666 / 23.78 | element 8 |
| 16 | 5.5496 | d16 | air |  |
| 17 | 14.2502 | 1.722 | 1.58913 / 61.14 | element 9 |
| 18 | -86.9086 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.2184 | -7.1086E-04 | 2.9893E-05 | -3.3152E-06 | 1.3762E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.52 | mm | 0.0221 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 9.54 | mm | 0.0382 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 15.91 | mm | 0.0636 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Misprint corrected:** A10 of surface 11 is printed -1.3762E-07. With the plus sign real rays 19
  degrees off the axis at the short focal length focus to 0.006 mm, with the printed sign to 0.23
  mm. Example 8 is the same lens with one more decimal; its list says "A10 = = 1.3762", without a
  minus.
