# Zoom lens, 10 elements, 6.999 to 56 mm, f/3.1 to 5.04

- lens: US8520135B2/example-2
- source: US8520135B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.999 to 56
- f_number: 3.1 to 5.04
- half_field_deg: 31.7 to 15.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 10 elements and 6 aspheric surfaces. The focal
length is 6.999 to 56 mm at f/3.1 to 5.04, with a half field of 31.7 to 15.85 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.99897 | 3.1 | 31.7 | 0.59976 | 31.33058 | 7.69341 | 4.51433 |
| 2 | 19.80013 | 3.7979 | 15.85 | 10.08933 | 8.25005 | 5.84941 | 10.90817 |
| 3 | 56.00002 | 5.0423 | 15.85 | 22.11095 | 1.59 | 21.8435 | 3.27745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.839 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 16.3344 | 3.8 | 1.72 / 43.69 | element 2 |
| 3 | 251.214 | d3 | air |  |
| 4 | 79.0802 | 0.8 | 1.883 / 38.5 | element 3 |
| 5 | 10.4013 | 3.9 | air |  |
| 6 | -15.6402 | 0.5 | 1.63494 / 23.22 | element 4, asphere |
| 7 | -11.2194 | 0.8 | 1.83481 / 42.71 | element 5, asphere |
| 8 | 20840 | 0.2 | air | asphere |
| 9 | 29.3362 | 2 | 1.8081 / 22.76 | element 6 |
| 10 | -42.8587 | d10 | air |  |
| 11 | infinity | 0.4 | air | stop |
| 12 | 12.5777 | 1.8 | 1.6935 / 51.8 | element 7, asphere |
| 13 | -87.4358 | 0.2 | air | asphere |
| 14 | 5.3985 | 2.4 | 1.497 / 81.54 | element 8 |
| 15 | 9.5055 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.5362 | d16 | air |  |
| 17 | 14.1406 | 1.6 | 1.6935 / 53.18 | element 10, asphere |
| 18 | 39.9405 | d18 | air |  |
| 19 | infinity | 0.901 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.53 | air |  |
| 21 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.3601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.0535 | 3.4485E-05 | -3.6491E-08 | 0 |
| 7 | -0.1837 | -6.5454E-06 | 4.1099E-06 | 0 |
| 8 | 8.5769 | 6.0909E-05 | 5.5779E-07 | 0 |
| 12 | -0.689 | 1.0899E-04 | 1.6473E-05 | 3.5467E-07 |
| 13 | 0 | 1.9328E-04 | 1.901E-05 | 4.8815E-07 |
| 17 | 0 | -1.2785E-05 | 6.0991E-07 | -2.5404E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.99897 | mm | 0.028 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.36011 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.7 deg, position 1 | 3.8 | mm | 0.076 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 19.80013 | mm | 0.0792 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.36035 | mm | 0.0099 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 56.00002 | mm | 0.224 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.36027 | mm | 0.028 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
