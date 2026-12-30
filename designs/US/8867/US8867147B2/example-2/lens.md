# Wide-angle lens, 12 elements, 20.4 mm, f/1.84

- lens: US8867147B2/example-2
- source: US8867147B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.4
- f_number: 1.84
- half_field_deg: 47.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith and method for manufacturing imaging lens". It has 12 elements and 3 aspheric surfaces.
The focal length is 20.4 mm at f/1.84, with a half field of 47.35 degrees. The table gives it
focused at infinity and at one near distance, to a magnification of -0.034.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d11 |
|---|---|---|---|
| 1 | infinity | 11.67 | 7.01 |
| 2 | 583.06 | 15.81 | 2.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.184 | 2.5 | 1.6779 / 55.34 | element 1 |
| 2 | 15.5 | 7.92 | air | asphere |
| 3 | 36.85 | 2 | 1.741 / 52.64 | element 2 |
| 4 | 24.431 | 9.97 | air | asphere |
| 5 | -45.723 | 2 | 1.49782 / 82.52 | element 3 |
| 6 | 64.259 | 1.29 | air |  |
| 7 | 58.335 | 6.52 | 1.8044 / 39.58 | element 4 |
| 8 | -77.755 | d8 | air |  |
| 9 | 44.405 | 1 | 1.83481 / 42.71 | element 5 |
| 10 | 21 | 8.44 | 1.62374 / 47.04 | element 6 |
| 11 | 112.446 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 51.855 | 7.86 | 1.49782 / 82.52 | element 7 |
| 14 | -55.109 | 1 | 1.77279 / 49.45 | element 8 |
| 15 | 337.63 | 0.1 | air |  |
| 16 | 40.646 | 9.15 | 1.49782 / 82.52 | element 9 |
| 17 | -50.439 | 4.1 | air |  |
| 18 | 125.172 | 5.52 | 1.49782 / 82.52 | element 10 |
| 19 | -52.959 | 0.1 | air |  |
| 20 | -115.391 | 1 | 1.8061 / 40.92 | element 11, asphere |
| 21 | 21.015 | 9.19 | 1.58913 / 61.13 | element 12 |
| 22 | -72.261 | 39.00484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.499 | -7.68272E-06 | -1.86678E-08 | -7.57497E-12 | -1.46293E-13 |
| 4 | -1.5449 | 2.20823E-05 | 1.24878E-08 | 1.05153E-10 | -3.04569E-14 |
| 20 | -1 | -1.10223E-05 | -8.84178E-10 | -7.31469E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.4 | mm | 0.0816 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 39.0048 | mm | 0.16 | printed | lens table of Example 2 in text.md |
| magnification_2 | magnification | position 2 | -0.0333333 |  | 0.0006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 11 of the patent change with the object distance. The table gives all
  printed settings.
