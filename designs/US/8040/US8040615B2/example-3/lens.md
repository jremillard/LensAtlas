# Zoom lens, 11 elements, 6.5 mm, f/3.7

- lens: US8040615B2/example-3
- source: US8040615B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.5
- f_number: 3.7
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped
therewith". It has 11 elements and 4 aspheric surfaces. The focal length is 6.5 mm at f/3.7, with a
half field of 4.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.096 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.9116 | 1.4 | 1.94595 / 17.98 | element 1 |
| 2 | 21.0025 | 6.1 | 1.49782 / 82.56 | element 2 |
| 3 | 347.3024 | 0.1 | air |  |
| 4 | 17.1452 | 4.7 | 1.49782 / 82.56 | element 3, asphere |
| 5 | 120.0854 | 0.9 | air |  |
| 6 | 1316.3968 | 1 | 1.85049 / 40.19 | element 4 |
| 7 | 4.844 | 2.2 | air | asphere |
| 8 | -38.8019 | 1 | 1.883 / 40.77 | element 5 |
| 9 | 11.8322 | 0.9 | air |  |
| 10 | 11.4204 | 1.6 | 1.94595 / 17.98 | element 6 |
| 11 | 74.3334 | 15.2396 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 5.0459 | 2.1 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -15.9483 | 0.1 | air |  |
| 15 | 25.7688 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 5.4774 | 0.7 | air |  |
| 17 | 61.0443 | 2 | 1.456 / 91.2 | element 9 |
| 18 | -15.0266 | 0 | air |  |
| 19 | infinity | 5.42736 | air |  |
| 20 | 10.2508 | 1 | 2.00069 / 25.46 | element 10 |
| 21 | 6.8801 | 3 | 1.456 / 91.2 | element 11 |
| 22 | -26.6761 | 6.85882 | air | asphere |
| 23 | infinity | 1.6 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 26 | infinity | 1.043524 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.5713 | 6.7232E-06 | 8.6587E-09 | 0 |
| 7 | -0.3556 | 1.1989E-05 | 4.3636E-06 | -1.6026E-07 |
| 13 | -0.8753 | -2.3382E-04 | 9.486E-06 | -9.8908E-07 |
| 22 | 0 | -1.4971E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.3018 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.04352). The
  patent means something else, or the number was misread.
- The space after surface 5, 11, 19, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
