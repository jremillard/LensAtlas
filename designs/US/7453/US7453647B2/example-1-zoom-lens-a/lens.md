# Zoom lens, 7 elements, 5.85 to 16.65 mm, f/2.77 to 5.1

- lens: US7453647B2/example-1-zoom-lens-a
- source: US7453647B2
- example: Example 1, zoom lens A, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.85 to 16.65
- f_number: 2.77 to 5.1
- half_field_deg: 34.36 to 11.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Commom zoom optical system". It has 7 elements and
2 aspheric surfaces. The focal length is 5.85 to 16.65 mm at f/2.77 to 5.1, with a half field of
34.36 to 11.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.85 | 2.77 | 34.36 | 16.2664 | 4.5682 | 0.983287 |
| 2 | 7.91 | 3.21 | 24.12 | 11.2138 | 7.1568 | 0.984797 |
| 3 | 16.65 | 5.1 | 11.575 | 3.6659 | 18.1686 | 0.992454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.9205 | 1.95 | 1.834 / 37.16 | element 1 |
| 2 | 10.8299 | 2 | air |  |
| 3 | -83.3957 | 0.9 | 1.62041 / 60.29 | element 2 |
| 4 | 9.7238 | 0.98 | air |  |
| 5 | 10.972 | 2.39 | 1.75519 / 27.51 | element 3 |
| 6 | 70.2969 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 20.0828 | 3 | 1.60602 / 57.44 | element 4, asphere |
| 9 | -14.8754 | 0.1 | air |  |
| 10 | 5.8436 | 2.5 | 1.72 / 46.02 | element 5 |
| 11 | -25.0045 | 1.5 | 1.75519 / 27.51 | element 6 |
| 12 | 3.892 | 1.14 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 100 | 2.5 | 1.58913 / 61.25 | element 7 |
| 15 | -8.6501 | 1 | air | asphere |
| 16 | infinity | 2.3 | 1.54437 / 70.51 |  |
| 17 | infinity | 0.33 | air |  |
| 18 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -6.1687 | -4.6911E-05 | -1.8646E-06 | 6.1417E-08 | -6.2733E-10 |
| 15 | 1.0692 | 1.0096E-03 | -8.0882E-06 | 1.5737E-07 | 6.9232E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.85 | mm | 0.0234 | printed | lens table of Example 1, zoom lens A in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.9999 | mm | 0.006 | printed | lens table of Example 1, zoom lens A in text.md |
| f_2 | focal length | position 2 | 7.91 | mm | 0.0316 | printed | lens table of Example 1, zoom lens A in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.9905 | mm | 0.006 | printed | lens table of Example 1, zoom lens A in text.md |
| f_3 | focal length | position 3 | 16.65 | mm | 0.0666 | printed | lens table of Example 1, zoom lens A in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.9901 | mm | 0.00832 | printed | lens table of Example 1, zoom lens A in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.983287). The
  patent means something else, or the number was misread.
