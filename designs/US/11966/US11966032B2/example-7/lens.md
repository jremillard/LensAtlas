# Zoom lens, 11 elements, 16.45 to 48.5 mm, f/3.67 to 6.52

- lens: US11966032B2/example-7
- source: US11966032B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.45 to 48.5
- f_number: 3.67 to 6.52
- half_field_deg: 43.04 to 15.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 11 elements and 5
aspheric surfaces. The focal length is 16.45 to 48.5 mm at f/3.67 to 6.52, with a half field of
43.04 to 15.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 16.45 | 3.67 | 43.04 | 23.92 | 5.33 | 3.62 | 10.05493 |
| 2 | 35 | 5.42 | 21.255 | 6.72 | 10.92 | 11.16 | 10.059784 |
| 3 | 48.5 | 6.52 | 15.77 | 2.05 | 14.92 | 15.15 | 10.056372 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.194 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 13.3339 | 0.1146 | 1.56093 / 36.64 | element 2 |
| 3 | 11.8585 | 4.98 | air | asphere |
| 4 | 20.3293 | 2.5326 | 1.92286 / 20.88 | element 3 |
| 5 | 36.1595 | d5 | air |  |
| 6 | 16.0234 | 1 | 1.83441 / 37.28 | element 4, asphere |
| 7 | 11.8242 | 3.3 | 1.755 / 52.33 | element 5 |
| 8 | 46.9472 | 1.5 | air |  |
| 9 | infinity | 2.1 | air | stop |
| 10 | 10.4476 | 0.7 | 1.953747 / 32.32 | element 6 |
| 11 | 7.2259 | 4 | 1.496997 / 81.61 | element 7 |
| 12 | -29.7417 | 1.4 | air |  |
| 13 | 15.1738 | 0.8 | 1.801387 / 45.45 | element 8, asphere |
| 14 | 10.8696 | 0.6 | air |  |
| 15 | 151.5835 | 0.8 | 1.788 / 47.35 | element 9 |
| 16 | 48.2029 | d16 | air |  |
| 17 | -21.9436 | 1 | 1.801387 / 45.45 | element 10, asphere |
| 18 | 250.0319 | d18 | air | asphere |
| 19 | -412.1948 | 4.5 | 1.953747 / 32.32 | element 11 |
| 20 | -31.6185 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.36194E-05 | 6.64302E-08 | -5.94762E-10 | 7.09446E-13 |
| 6 | 0 | -1.51373E-05 | -1.50803E-07 | 2.94929E-09 | -4.7816E-11 |
| 13 | 0 | -8.76066E-05 | 2.15101E-07 | -3.75172E-08 | 1.39218E-09 |
| 17 | 0 | 4.14606E-05 | 2.35903E-07 | -2.11292E-08 | 3.33497E-10 |
| 18 | 0 | 7.60623E-05 | -2.20545E-07 | -8.35741E-09 | 1.26712E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.45 | mm | 0.0658 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.05 | mm | 0.0402 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.04 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.05 | mm | 0.0402 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.05 | mm | 0.0402 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 13.7043). The
  patent means something else, or the number was misread.
- Surface 9 is the plane stop. The file had its number, 9, as radius.
