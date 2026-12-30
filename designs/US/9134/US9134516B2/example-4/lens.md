# Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.7

- lens: US9134516B2/example-4
- source: US9134516B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 12.6
- f_number: 3.6 to 5.7
- half_field_deg: 50.3 to 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 11 elements and 3 aspheric surfaces. The focal length is 6.9 to
12.6 mm at f/3.6 to 5.7, with a half field of 50.3 to 32.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d19 |
|---|---|---|---|---|---|
| 1 | 6.9 | 3.6 | 50.3 | 17.27 | 13.752812 |
| 2 | 9.5 | 4.5 | 40.05 | 8.36 | 17.85165 |
| 3 | 12.6 | 5.7 | 32.2 | 2.5 | 22.779107 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.218 | 1.6 | 1.6935 / 53.2 | element 1 |
| 2 | 8.486 | 8.88 | air | asphere |
| 3 | -85.938 | 1 | 1.77377 / 47.26 | element 2 |
| 4 | 16.755 | 4.18 | air | asphere |
| 5 | 34.143 | 1 | 1.49782 / 82.51 | element 3 |
| 6 | 12.785 | 3.21 | 1.834 / 37.16 | element 4 |
| 7 | 55.13 | d7 | air |  |
| 8 | 17.155 | 1.2 | 1.58144 / 40.95 | element 5 |
| 9 | 126.426 | 4.23 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 14.464 | 2 | 1.49782 / 82.56 | element 6 |
| 12 | -15.477 | 0.8 | 1.744 / 44.82 | element 7 |
| 13 | 32.383 | 1.5 | air |  |
| 14 | 16.21 | 0.8 | 1.85026 / 32.35 | element 8 |
| 15 | 9.933 | 2.37 | 1.5168 / 64.11 | element 9 |
| 16 | -49.763 | 5.3 | air |  |
| 17 | 31.652 | 4 | 1.49782 / 82.56 | element 10 |
| 18 | -10.419 | 1 | 1.77377 / 47.26 | element 11 |
| 19 | -32.091 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.7308 | 2.069E-04 | -1.1693E-06 | 1.0071E-08 | -6.6985E-11 |
| 4 | -9.0763 | 3.2203E-04 | -1.6297E-06 | 1.3613E-08 | 4.4349E-11 |
| 19 | -0.1826 | 7.6664E-05 | -9.8983E-08 | 4.4188E-10 | 3.809E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.75 | mm | 0.055 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.3 deg, position 1 | 7.95 | mm | 0.159 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.84 | mm | 0.0714 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.77 | mm | 0.0911 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
