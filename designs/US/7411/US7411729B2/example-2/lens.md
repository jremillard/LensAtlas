# Zoom lens, 4 elements, 3.219 to 8.487 mm, f/2.8 to 4.84

- lens: US7411729B2/example-2
- source: US7411729B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.219 to 8.487
- f_number: 2.8 to 4.84
- half_field_deg: 38.1 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Optical filter, method of manufacturing optical
filter, optical system, and imaging apparatus". It has 4 elements and 6 aspheric surfaces. The
focal length is 3.219 to 8.487 mm at f/2.8 to 4.84, with a half field of 38.1 to 14.4 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.219 | 2.8 | 38.1 | 5.83321 | 0.65023 | 0.502912 |
| 2 | 5.073 | 3.52 | 24.7 | 3.29698 | 2.25107 | 0.504151 |
| 3 | 8.487 | 4.84 | 14.4 | 1.52569 | 5.19828 | 0.50677 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.898 | 0.67 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 6.245 | d2 | air | asphere |
| 3 | infinity | 0.75 | air | stop |
| 4 | 2.581 | 1.4 | 1.52542 / 55.78 | element 2, asphere |
| 5 | -3.679 | 1.02 | air | asphere |
| 6 | -8.795 | 0.99 | 1.60687 / 27.03 | element 3 |
| 7 | 3.222 | d7 | air | asphere |
| 8 | 19.576 | 0.88 | 1.52542 / 55.78 | element 4 |
| 9 | -7.913 | 1.4 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.4963E-03 | 1.1928E-03 | -6.1456E-05 |
| 2 | 0 | -5.9954E-03 | 1.8182E-03 | 5.4713E-06 |
| 4 | -1.992 | 6.8196E-03 | -4.6381E-04 | 0 |
| 5 | 0 | 1.1181E-02 | -1.202E-03 | 8.4288E-05 |
| 7 | 3.1471 | -1.3938E-02 | 4.6177E-03 | -1.5879E-03 |
| 9 | -0.7915 | 6.563E-03 | -1.163E-03 | 7.055E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.219 | mm | 0.0129 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.073 | mm | 0.0203 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 8.487 | mm | 0.0339 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
