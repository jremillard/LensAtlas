# Zoom lens, 8 elements, 4.37 to 25.1 mm, f/2.6 to 6.63

- lens: US8427758B2/example-3
- source: US8427758B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 25.1
- f_number: 2.6 to 6.63
- half_field_deg: 46.78 to 8.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 4.37 to 25.1 mm at f/2.6 to
6.63, with a half field of 46.78 to 8.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 2.6 | 46.78 | 17.75 | 1.51 | 2.3 | 4.71 |
| 2 | 11.88 | 3.95 | 17.31 | 4.06 | 4.85 | 5.43 | 6.01 |
| 3 | 25.1 | 6.63 | 8.355 | 0.5 | 10.81 | 11.49 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.65 | 0.45 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 4.462 | 1.3 | air | asphere |
| 3 | 8.425 | 2 | 1.63493 / 23.9 | element 2 |
| 4 | 31.783 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.583 | 1.99 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 31.019 | 0.35 | 1.68893 / 31.07 | element 4 |
| 8 | 3.996 | 0.51 | air |  |
| 9 | 5.972 | 1.27 | 1.497 / 81.54 | element 5, asphere |
| 10 | -13.931 | d10 | air | asphere |
| 11 | -164.384 | 0.5 | 1.53071 / 55.69 | element 6 |
| 12 | 9.954 | d12 | air | asphere |
| 13 | 68.341 | 1.8 | 1.53071 / 55.69 | element 7 |
| 14 | -10.335 | d14 | air | asphere |
| 15 | -25 | 0.6 | 1.51633 / 64.14 | element 8, asphere |
| 16 | -25 | 0.35 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.91736E-05 | -9.82214E-06 | 1.38631E-07 | -5.91818E-10 |
| 2 | -0.761 | 3.48404E-04 | -1.19235E-05 | -1.21454E-07 | 0 |
| 4 | 0 | 6.16666E-05 | 2.32444E-06 | -6.29438E-07 | 1.38917E-08 |
| 6 | -0.373 | 2.06263E-04 | -8.01337E-06 | 9.59479E-07 | 0 |
| 9 | -0.859 | -7.45192E-04 | 5.5646E-05 | 0 | 0 |
| 10 | 0 | -3.62399E-04 | 2.08596E-05 | 4.79844E-06 | 0 |
| 12 | 0 | 8.40737E-04 | -2.54416E-05 | 0 | 0 |
| 14 | 0 | 1.8996E-04 | -3.4151E-06 | 4.60717E-08 | 0 |
| 15 | 0 | -5.5669E-05 | -1.341E-05 | -3.2484E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 46.78 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.88 | mm | 0.0475 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 25.1 | mm | 0.1 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.41797). The
  patent means something else, or the number was misread.
