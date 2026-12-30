# Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.8

- lens: US9134516B2/example-3
- source: US9134516B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 12.6
- f_number: 3.6 to 5.8
- half_field_deg: 50.25 to 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 11 elements and 3 aspheric surfaces. The focal length is 6.9 to
12.6 mm at f/3.6 to 5.8, with a half field of 50.25 to 32.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 6.9 | 3.6 | 50.25 | 17.63 | 13.746496 |
| 2 | 9.5 | 4.5 | 40.16 | 8.4 | 17.836467 |
| 3 | 12.6 | 5.8 | 32.2 | 2.5 | 22.614489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28 | 1.6 | 1.6935 / 53.2 | element 1 |
| 2 | 8.495 | 9.76 | air | asphere |
| 3 | 200 | 1 | 1.77377 / 47.26 | element 2 |
| 4 | 15.838 | 2.07 | air | asphere |
| 5 | 100 | 1 | 1.49782 / 82.51 | element 3 |
| 6 | 14.186 | 1 | air |  |
| 7 | 14.374 | 3.07 | 1.834 / 37.16 | element 4 |
| 8 | 89.287 | d8 | air |  |
| 9 | 17.626 | 1.2 | 1.58144 / 40.95 | element 5 |
| 10 | 62.264 | 4.2 | air |  |
| 11 | infinity | 1.57 | air | stop |
| 12 | 13.076 | 2 | 1.49782 / 82.56 | element 6 |
| 13 | -16.252 | 0.8 | 1.744 / 44.82 | element 7 |
| 14 | 38.478 | 1.5 | air |  |
| 15 | 14.779 | 0.8 | 1.72 / 50.23 | element 8 |
| 16 | 8.396 | 2.24 | 1.49782 / 82.56 | element 9 |
| 17 | -70.521 | 5.34 | air |  |
| 18 | 51.335 | 4 | 1.49782 / 82.56 | element 10 |
| 19 | -8.041 | 1 | 1.77377 / 47.26 | element 11 |
| 20 | -21.845 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.4129 | 1.44101E-04 | -6.12435E-08 | 8.13617E-09 | -6.44294E-11 |
| 4 | -8.0711 | 3.13414E-04 | -3.21846E-06 | 4.49062E-08 | -1.40653E-10 |
| 20 | -4.7168 | 1.95185E-05 | -1.47476E-06 | 5.1611E-08 | -7.20439E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.25 deg, position 1 | 7.95 | mm | 0.159 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.89 | mm | 0.0556 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.67 | mm | 0.0747 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 13.7465),
  `bf_2` (calculated 17.8365), `bf_3` (calculated 22.6145). The patent means something else, or the
  number was misread.
