# Zoom lens, 5 elements, 5.6 to 16 mm, f/2.69 to 4.29

- lens: US7542215B2/example-5
- source: US7542215B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16
- f_number: 2.69 to 4.29
- half_field_deg: 33.95 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 3 aspheric surfaces. The focal length is 5.6 to 16 mm at f/2.69 to
4.29, with a half field of 33.95 to 12.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.25 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.69 | 33.95 | 15.17873 | 6.46181 | 2.06797 |
| 2 | 9.5 | 3.29 | 20.55 | 6.04837 | 9.21966 | 2.067769 |
| 3 | 16 | 4.29 | 12.35 | 0.72232 | 13.81607 | 2.067366 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.6857 | 1.05 | 1.85135 / 40.1 | element 1 |
| 2 | 5.0888 | 1.6578 | air | asphere |
| 3 | 7.9288 | 1.65 | 1.84666 / 23.78 | element 2 |
| 4 | 16.7722 | d4 | air |  |
| 5 | 4.8421 | 1.8 | 1.6935 / 53.22 | element 3 |
| 6 | 234.7727 | 0.108 | air | asphere |
| 7 | 34.6361 | 1.7014 | 1.84666 / 23.78 | element 4 |
| 8 | 5.2926 | 0.5 | air |  |
| 9 | -301.0653 | 1 | 1.6935 / 53.22 | element 5 |
| 10 | -7.7243 | d10 | air | asphere |
| 11 | infinity | 0.76 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.7293 | 3.01792E-04 | 5.54304E-07 | 1.26526E-07 | -1.36967E-09 |
| 6 | -100 | 1.52083E-03 | 9.20001E-07 | -2.74051E-06 | -8.7885E-08 |
| 10 | -2.0035 | -4.98255E-04 | -1.32297E-05 | 1.23281E-05 | 8.52919E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.27388 | mm | 0.0091 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.27388 | mm | 0.0091 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.27388 | mm | 0.0091 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 2.06797),
  `bf_2` (calculated 2.06777), `bf_3` (calculated 2.06737). The patent means something else, or the
  number was misread.
