# Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.6 to 5.86

- lens: US8369021B2/example-1
- source: US8369021B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 29.3
- f_number: 3.6 to 5.86
- half_field_deg: 41.35 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 8 elements and 3 aspheric surfaces. The
focal length is 10.25 to 29.3 mm at f/3.6 to 5.86, with a half field of 41.35 to 16.2 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10.25 | 3.6 | 41.35 | 21.31135 | 10.96792 | 5.116193 |
| 2 | 17.3 | 4.5 | 26.5 | 8.63141 | 18.43769 | 5.115938 |
| 3 | 29.3 | 5.86 | 16.2 | 1.08108 | 31.15218 | 5.115368 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.5785 | 1.3 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 8.0567 | 5.7929 | air | asphere |
| 3 | -91.457 | 1 | 1.618 / 63.4 | element 2 |
| 4 | 39.4179 | 1.185 | air |  |
| 5 | 19.9537 | 2.4 | 1.84666 / 23.8 | element 3 |
| 6 | 62.1323 | d6 | air |  |
| 7 | 13.4068 | 1.594 | 1.6968 / 55.5 | element 4 |
| 8 | 57.0304 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 12.7614 | 2 | 1.603 / 65.5 | element 5 |
| 11 | -76.8213 | 1 | 1.90366 / 31.3 | element 6 |
| 12 | 20.9431 | 3.7407 | air |  |
| 13 | 26.3626 | 3 | 1.49782 / 82.6 | element 7 |
| 14 | -14.2354 | 1 | 1.8061 / 40.4 | element 8 |
| 15 | -51.9777 | d15 | air | asphere |
| 16 | infinity | 3.5 | 1.5168 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7882 | -1.2931E-05 | 7.9952E-08 | -6.2738E-11 | -6.5001E-13 |
| 2 | -0.6956 | 5.7311E-05 | 3.7193E-07 | 1.8325E-09 | 3.4466E-11 |
| 15 | -154.5916 | 4.176E-05 | 4.396E-06 | -1.8593E-08 | -2.2389E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 29.3 | mm | 0.117 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 5.11619),
  `bf_2` (calculated 5.11594), `bf_3` (calculated 5.11537). The patent means something else, or the
  number was misread.
