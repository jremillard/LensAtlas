# Zoom lens, 5 elements, 36.119 to 67.454 mm, f/4.66 to 7.04

- lens: US6064531A/example-1
- source: US6064531A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.119 to 67.454
- f_number: 4.66 to 7.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 36.119 to 67.454 mm at f/4.66 to 7.04. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 36.119 | 4.662 | not given | 3.27339 | 10.8004 | 11.859751 |
| 2 | 67.454 | 7.041 | not given | 12.01227 | 2 | 36.828501 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.0519 | 2.6 | 1.72916 / 54.68 | element 1 |
| 2 | 42.9565 | 1.6368 | 1.84666 / 23.78 | element 2 |
| 3 | 22.1906 | d3 | air |  |
| 4 | infinity | 3.5781 | air | stop |
| 5 | -7.7012 | 1.3226 | 1.58144 / 40.77 | element 3 |
| 6 | -12.4925 | 0.1 | air |  |
| 7 | -618.1412 | 3.5 | 1.52542 / 55.78 | element 4 |
| 8 | -9.4245 | d8 | air | asphere |
| 9 | -14.119 | 1.9 | 1.52542 / 55.78 | element 5, asphere |
| 10 | -1435.7758 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.3146E-04 | 1.6258E-06 | -3.674E-08 | 7.7579E-10 |
| 9 | 0 | 7.2761E-05 | 4.7153E-07 | -6.5433E-09 | 3.4156E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.119 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.86 | mm | 0.0474 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 67.454 | mm | 0.27 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.829 | mm | 0.0337 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 36.8285). The
  patent means something else, or the number was misread.
