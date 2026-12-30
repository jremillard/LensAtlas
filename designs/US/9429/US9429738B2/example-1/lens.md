# Zoom lens, 20 elements, 72.5 mm, f/4.57

- lens: US9429738B2/example-1
- source: US9429738B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.5
- f_number: 4.57
- half_field_deg: 6.45
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus having the same".
It has 20 elements and 3 aspheric surfaces. The focal length is 72.5 mm at f/4.57, with a half field
of 6.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.445 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.514322 |  |
| 2 | infinity | 0.1 | air |  |
| 3 | 162.3021 | 4.128 | 1.528457 | element 1 |
| 4 | -338.8649 | 0.2 | air |  |
| 5 | 60.6463 | 1.9473 | 1.787032 | element 2 |
| 6 | 39.5506 | 5.2126 | 1.604144 | element 3 |
| 7 | 76.6326 | 0.2 | 1.5233 | element 4 |
| 8 | 76.6326 | 0.2 | 1.5538 | element 5, asphere |
| 9 | 76.6327 | 3.5 | air | asphere |
| 10 | 1971.1306 | 1.5 | 1.59054 | element 6 |
| 11 | 31.1213 | 3.5 | 1.836491 | element 7 |
| 12 | 49.744 | 3.9343 | air |  |
| 13 | -50.6124 | 1.4 | 1.635061 | element 8 |
| 14 | 377.739 | 1.8271 | 1.715106 | element 9 |
| 15 | 433.3623 | 43.43817 | air |  |
| 16 | infinity | 1.3 | air | stop |
| 17 | 45.1408 | 6.5901 | 1.59054 | element 10 |
| 18 | -66.8046 | 1.5 | 1.608532 | element 11 |
| 19 | -119.4217 | 11.7923 | air |  |
| 20 | 46.3036 | 5.6432 | 1.49598 | element 12 |
| 21 | -39.4507 | 1.4 | 1.799015 | element 13 |
| 22 | 43.2135 | 0.1 | air |  |
| 23 | 24.3525 | 4.399 | 1.544572 | element 14, asphere |
| 24 | 103.2618 | 0.5 | air |  |
| 25 | 50.0781 | 2.226 | 1.733087 | element 15 |
| 26 | 35.3167 | 2.5 | 1.49598 | element 16 |
| 27 | 51.5671 | 3.5 | air |  |
| 28 | 69.8085 | 3.6512 | 1.787032 | element 17 |
| 29 | -72.4518 | 2.5 | 1.648205 | element 18 |
| 30 | 30.7143 | 11.8372 | air |  |
| 31 | 38.3881 | 4 | 1.608532 | element 19 |
| 32 | -89.2924 | 2.4352 | air |  |
| 33 | -26.7709 | 1.4 | 1.59054 | element 20 |
| 34 | -406.7806 | 46.932487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.5415E-05 | 3.9619E-10 | 1.0787E-11 | -2.7463E-14 | 0 |
| 9 | -0.2909 | 0 | 1.6828E-08 | -6.0959E-11 | 9.6518E-14 | -4.5966E-17 |
| 23 | -0.1789 | 0 | -2.5247E-06 | -1.6008E-09 | 2.6705E-12 | -9.1305E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.5 | mm | 0.29 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 46.73878 | mm | 0.187 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 6.445 deg | 8.91 | mm | 0.178 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 46.9325), `ih`
  (calculated 8.14476). The patent means something else, or the number was misread.
- The space after surface 9, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
