# Zoom lens, 9 elements, 20.99 to 34.98 mm, f/3.5 to 4.5

- lens: US5371631A/example-3
- source: US5371631A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.99 to 34.98
- f_number: 3.5 to 4.5
- half_field_deg: 46.1 to 32.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 20.99 to 34.98 mm at f/3.5 to 4.5, with a half
field of 46.1 to 32.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 20.99 | 3.5 | 46.1 | 1 | 10.814 | 4.116617 |
| 2 | 27.11 | 4 | 39.71 | 2.267 | 4.996 | 14.318973 |
| 3 | 34.98 | 4.5 | 32.32 | 1.415 | 1 | 26.273248 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2009 | 1.711 | 1.6516 / 58.52 | element 1 |
| 2 | 13.0061 | 3.147 | air |  |
| 3 | 19.7352 | 5.639 | 1.69895 / 30.12 | element 2 |
| 4 | 117.8357 | 2.263 | air |  |
| 5 | -139.6521 | 2.461 | 1.7555 / 25.07 | element 3 |
| 6 | 28.941 | 3.84 | 1.788 / 47.38 | element 4 |
| 7 | 235.2346 | d7 | air |  |
| 8 | 31.0843 | 1.954 | 1.6968 / 56.49 | element 5 |
| 9 | -27.4786 | 0.366 | air |  |
| 10 | -15.2087 | 3.017 | 1.5927 / 35.29 | element 6 |
| 11 | 73.5809 | 0.165 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 70.3566 | 3.848 | 1.6968 / 56.49 | element 7 |
| 14 | -14.3674 | d14 | air | asphere |
| 15 | -31.3834 | 2.655 | 1.6583 / 57.33 | element 8 |
| 16 | -17.8283 | 3.282 | air | asphere |
| 17 | -12.0595 | 1.7 | 1.6968 / 56.49 | element 9 |
| 18 | -182.1759 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 6.2703E-05 | 1.8438E-07 | 1E-09 |
| 16 | 0 | -2.6148E-05 | 9.0155E-08 | 9.1176E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.99 | mm | 0.084 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 27.11 | mm | 0.108 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 34.98 | mm | 0.14 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 6464 degrees for the third 2ω. It is read as 64.64 degrees.
- A4 of surface 16: the patent prints 2.6148e-05. With that number rays don't focus. With the
  opposite sign they do, at all positions, so the printed number is a misprint and -2.6148e-05 is
  used.
