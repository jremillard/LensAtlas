# Wide-angle lens, 14 elements, 18.4 mm, f/1.84

- lens: US8867147B2/example-3
- source: US8867147B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.4
- f_number: 1.84
- half_field_deg: 50.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith and method for manufacturing imaging lens". It has 14 elements and 3 aspheric surfaces.
The focal length is 18.4 mm at f/1.84, with a half field of 50.15 degrees. The table gives it
focused at infinity and at one near distance, to a magnification of -0.033.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d21 | d26 |
|---|---|---|---|
| 1 | infinity | 3.25 | 40.048825 |
| 2 | 532.34 | 2.61 | 40.678825 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.689 | 2.5 | 1.6779 / 55.34 | element 1 |
| 2 | 15.662 | 12.59 | air | asphere |
| 3 | 49.621 | 2 | 1.741 / 52.64 | element 2 |
| 4 | 24.385 | 10.01 | air | asphere |
| 5 | -52.182 | 2 | 1.49782 / 82.52 | element 3 |
| 6 | 48.151 | 3.96 | air |  |
| 7 | 42.796 | 7.47 | 1.8044 / 39.58 | element 4 |
| 8 | -70.815 | 0.8 | air |  |
| 9 | 29.872 | 3 | 1.83481 / 42.71 | element 5 |
| 10 | 22.318 | 4.17 | air |  |
| 11 | 38.373 | 1 | 1.62374 / 47.04 | element 6 |
| 12 | 18.57 | 10.45 | 1.5168 / 64.1 | element 7 |
| 13 | -44.148 | 0.1 | air |  |
| 14 | infinity | 5 | air | stop |
| 15 | -51.745 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 81.989 | 0.1 | air |  |
| 17 | 38.285 | 4.9 | 1.57099 / 50.8 | element 9 |
| 18 | -193.104 | 0.11 | air |  |
| 19 | -249.218 | 1 | 1.77279 / 49.45 | element 10 |
| 20 | 41.277 | 8.31 | 1.49782 / 82.52 | element 11 |
| 21 | -37.82 | d21 | air |  |
| 22 | 46.769 | 7.54 | 1.49782 / 82.52 | element 12 |
| 23 | -42.145 | 0.1 | air |  |
| 24 | -602.68 | 1 | 1.8061 / 40.92 | element 13, asphere |
| 25 | 23.141 | 7.63 | 1.58913 / 61.13 | element 14 |
| 26 | -97.706 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9329 | 7.1246E-06 | 1.5023E-08 | -5.7385E-11 | 0 |
| 4 | 1.0611 | 5.9249E-06 | 1.1348E-08 | 8.2102E-11 | 0 |
| 24 | 0 | -6.7821E-06 | -7.6951E-09 | 3.1216E-11 | -7.677E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.05 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 40.6788 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.0333333 |  | 0.0006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 21 of the patent changes with the object distance. The table gives all
  printed settings.
