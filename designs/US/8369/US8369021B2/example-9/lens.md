# Zoom lens, 8 elements, 10.25 to 27 mm, f/3.18 to 5.31

- lens: US8369021B2/example-9
- source: US8369021B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 27
- f_number: 3.18 to 5.31
- half_field_deg: 41.35 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 8 elements and 2 aspheric surfaces. The
focal length is 10.25 to 27 mm at f/3.18 to 5.31, with a half field of 41.35 to 17.5 degrees. The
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
| 1 | 10.25 | 3.18 | 41.35 | 20.00031 | 14.8367 | 0.500047 |
| 2 | 17.3 | 4.07 | 26.45 | 7.49502 | 22.50971 | 0.50023 |
| 3 | 27 | 5.31 | 17.5 | 0.96317 | 33.0669 | 0.500616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.4187 | 1 | 1.76802 / 49.2 | element 1 |
| 2 | 8.251 | 5.99 | air | asphere |
| 3 | 100 | 1 | 1.603 / 65.4 | element 2 |
| 4 | 26.7669 | 1.7494 | air |  |
| 5 | 18.6438 | 2.0628 | 1.84666 / 23.8 | element 3 |
| 6 | 38.9733 | d6 | air |  |
| 7 | 20.5516 | 1.6053 | 1.497 / 81.6 | element 4 |
| 8 | -405.999 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.8321 | 2.5 | 1.755 / 52.3 | element 5 |
| 11 | 195.6077 | 1.0545 | 2.0033 / 28.3 | element 6 |
| 12 | 18.5805 | 3.5589 | air |  |
| 13 | 22.8835 | 6.2633 | 1.497 / 81.6 | element 7 |
| 14 | -13.2799 | 1 | 1.883 / 40.8 | element 8 |
| 15 | -41.6179 | d15 | air | asphere |
| 16 | infinity | 3.07 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6526 | 3.4731E-05 | 5.7359E-07 | -4.0968E-09 | 3.5914E-11 |
| 15 | -137.5884 | -9.1968E-05 | 8.9328E-06 | -1.7455E-07 | 1.9436E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
