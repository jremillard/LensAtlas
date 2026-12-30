# Wide-angle lens, 12 elements, 20.5 mm, f/1.85

- lens: US8867147B2/example-4
- source: US8867147B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.5
- f_number: 1.85
- half_field_deg: 47.25
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith and method for manufacturing imaging lens". It has 12 elements and 3 aspheric surfaces.
The focal length is 20.5 mm at f/1.85, with a half field of 47.25 degrees. The table gives it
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d10 |
|---|---|---|---|
| 1 | infinity | 1.05 | 6.23 |
| 2 | 591.96 | 2.48 | 4.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.744 | 2.5 | 1.6779 / 55.34 | element 1 |
| 2 | 15.5 | 6.48 | air | asphere |
| 3 | 34.255 | 2 | 1.741 / 52.64 | element 2 |
| 4 | 25.218 | 10.88 | air | asphere |
| 5 | -57.486 | 2 | 1.49782 / 82.52 | element 3 |
| 6 | 38.579 | 8.73 | 1.8044 / 39.58 | element 4 |
| 7 | -1431.273 | d7 | air |  |
| 8 | 53.305 | 1 | 1.83481 / 42.71 | element 5 |
| 9 | 37.094 | 6.02 | 1.62374 / 47.04 | element 6 |
| 10 | 507.844 | d10 | air |  |
| 11 | infinity | 12.08 | air | stop |
| 12 | 258.113 | 8.66 | 1.49782 / 82.52 | element 7 |
| 13 | -27.323 | 1 | 1.77279 / 49.45 | element 8 |
| 14 | -85.607 | 0.1 | air |  |
| 15 | 27.957 | 10.77 | 1.49782 / 82.52 | element 9 |
| 16 | -87.769 | 4.29 | air |  |
| 17 | 156.732 | 5.08 | 1.49782 / 82.52 | element 10 |
| 18 | -69.917 | 0.1 | air |  |
| 19 | -272.32 | 1 | 1.8061 / 40.92 | element 11, asphere |
| 20 | 21 | 9.47 | 1.58913 / 61.13 | element 12 |
| 21 | -75.047 | 39.002482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.558 | -1.36385E-05 | -2.7802E-08 | -6.54972E-11 | 5.23238E-14 |
| 4 | -1.2325 | 2.45601E-05 | 3.40714E-08 | 1.25606E-10 | -1.51997E-14 |
| 19 | -1 | -1.35372E-05 | -1.06042E-08 | -1.45748E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 39.0025 | mm | 0.16 | printed | lens table of Example 4 in text.md |
| magnification_2 | magnification | position 2 | -0.0333333 |  | 0.0006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 7, 10 of the patent change with the object distance. The table gives all
  printed settings.
