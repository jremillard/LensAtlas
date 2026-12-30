# Zoom lens, 15 elements, 9.3 to 29.1 mm, f/1.8 to 2.9

- lens: US10409043B2/example-6
- source: US10409043B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.3 to 29.1
- f_number: 1.8 to 2.9
- half_field_deg: 40.9 to 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus and method for manufacturing variable magnification optical system". It has 15 elements
and 7 aspheric surfaces. The focal length is 9.3 to 29.1 mm at f/1.8 to 2.9, with a half field of
40.9 to 15.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d13 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.3 | 1.8 | 40.9 | 1.2 | 25.66 | 1.5 | 5.1 | 9.82 |
| 2 | 19.1 | 2.5 | 22.7 | 10.52 | 6.03 | 1.61 | 9.21 | 16.26 |
| 3 | 29.1 | 2.9 | 15.15 | 22.4 | 1.5 | 1.5 | 13.32 | 18.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.656 | 1.6 | 1.94595 / 17.98 | element 1 |
| 2 | 37.84 | 4.41 | 1.804 / 46.6 | element 2 |
| 3 | 233.428 | d3 | air |  |
| 4 | 4632.762 | 0.2 | 1.56093 / 36.64 | element 3, asphere |
| 5 | 109.44 | 1.5 | 1.83481 / 42.73 | element 4 |
| 6 | 11.704 | 6.92 | air |  |
| 7 | -23.983 | 1 | 1.6968 / 55.52 | element 5 |
| 8 | 45.374 | 0.84 | air |  |
| 9 | 52.381 | 4.25 | 1.79504 / 28.69 | element 6 |
| 10 | -21.378 | 1.3 | air |  |
| 11 | -13.669 | 0 | air |  |
| 12 | -13.669 | 0.9 | 1.7433 / 49.26 | element 7 |
| 13 | -20.257 | d13 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 20.62 | 3.77 | 1.55332 / 71.67 | element 8, asphere |
| 16 | -59.068 | 0.15 | air | asphere |
| 17 | 73.847 | 7.46 | 1.80809 / 22.74 | element 9 |
| 18 | -17.447 | 0.9 | 1.7552 / 27.57 | element 10 |
| 19 | 32.86 | 2.95 | air |  |
| 20 | -133.34 | 0.9 | 1.84666 / 23.78 | element 11 |
| 21 | 22.909 | 4.14 | 1.49782 / 82.57 | element 12 |
| 22 | -18.768 | 0.5 | air |  |
| 23 | 23.489 | 2.71 | 1.4971 / 81.49 | element 13, asphere |
| 24 | -70 | d24 | air | asphere |
| 25 | 75.36 | 0.8 | 1.59319 / 67.9 | element 14 |
| 26 | 20.437 | d26 | air |  |
| 27 | 29.723 | 2.36 | 1.4971 / 81.49 | element 15, asphere |
| 28 | 2125.803 | d28 | air |  |
| 29 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 30 | infinity | 1.11 | air |  |
| 31 | infinity | 1.59 | 1.5168 / 63.88 |  |
| 32 | infinity | 0.3 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 63.88 |  |
| 34 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.14925E-05 | -1.40193E-07 | 3.89689E-10 | -2.54524E-13 |
| 13 | 0 | -1.53196E-05 | -7.94859E-08 | -1.88545E-11 | -1.26565E-12 |
| 15 | 0 | -9.91269E-06 | 7.57161E-08 | 3.07024E-11 | 0 |
| 16 | 0 | 3.48959E-05 | 8.65483E-08 | 0 | 0 |
| 23 | 0 | -1.31286E-05 | -1.33696E-07 | 0 | 0 |
| 24 | 0 | -2.92174E-06 | -1.15116E-07 | 6.91626E-11 | 8.7823E-13 |
| 27 | 0 | -1.97816E-06 | -1.62889E-08 | 1.79202E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.3 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 19.1 | mm | 0.0764 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 19.2136). The
  patent means something else, or the number was misread.
