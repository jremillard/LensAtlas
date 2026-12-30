# Zoom lens, 20 elements, 71.5 mm, f/4.57

- lens: US9429738B2/example-2
- source: US9429738B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.5
- f_number: 4.57
- half_field_deg: 6.54
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus having the same".
It has 20 elements and 3 aspheric surfaces. The focal length is 71.5 mm at f/4.57, with a half field
of 6.54 degrees.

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
- Half field: 6.535 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.514322 |  |
| 2 | infinity | 0.084 | air |  |
| 3 | 104.1487 | 4.2338 | 1.544572 | element 1 |
| 4 | 3764.8349 | 0.2 | air |  |
| 5 | 92.8285 | 1.5 | 1.787032 | element 2 |
| 6 | 48.4504 | 4.582 | 1.692974 | element 3 |
| 7 | 125 | 0.2 | 1.5233 | element 4 |
| 8 | 125 | 0.2 | 1.5538 | element 5, asphere |
| 9 | 125.0001 | 2.5 | air | asphere |
| 10 | 309.0696 | 1.519 | 1.59054 | element 6 |
| 11 | 28.6653 | 3.1912 | 1.836491 | element 7 |
| 12 | 46.1966 | 3.5171 | air |  |
| 13 | -51.6803 | 1.3 | 1.647491 | element 8 |
| 14 | 169.7247 | 1.5 | 1.647491 | element 9 |
| 15 | 162.6744 | 41.74977 | air |  |
| 16 | infinity | 1.8 | air | stop |
| 17 | 51.0889 | 5.9661 | 1.59054 | element 10 |
| 18 | -40 | 1 | 1.608532 | element 11 |
| 19 | -119.6454 | 10 | air |  |
| 20 | 37.235 | 4.8169 | 1.49598 | element 12 |
| 21 | -92.99 | 1.3 | 1.799015 | element 13 |
| 22 | 40.8865 | 0.1 | air |  |
| 23 | 23.158 | 3.8452 | 1.544572 | element 14, asphere |
| 24 | 55.2954 | 0.5 | air |  |
| 25 | 33.5464 | 2.2124 | 1.836491 | element 15 |
| 26 | 27.671 | 2.5 | 1.49598 | element 16 |
| 27 | 34.622 | 4.6969 | air |  |
| 28 | 39.0433 | 4 | 1.787032 | element 17 |
| 29 | -47.5285 | 1.8101 | 1.798375 | element 18 |
| 30 | 20.6959 | 5.8812 | air |  |
| 31 | 27.301 | 3.8357 | 1.563387 | element 19 |
| 32 | -53.1056 | 1.5429 | air |  |
| 33 | -25.4384 | 3 | 1.692974 | element 20 |
| 34 | -121.6843 | 55.165505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.4345E-05 | -6.4843E-10 | 2.5512E-12 | -6.7302E-15 | 0 |
| 9 | -0.505 | 0 | -4.6934E-08 | -2.7663E-11 | 2.6292E-14 | -2.0608E-17 |
| 23 | -0.113 | 0 | -1.5158E-06 | -2.4883E-10 | 7.1991E-13 | 2.5938E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.5 | mm | 0.286 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 55.00355 | mm | 0.22 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 6.535 deg | 8.91 | mm | 0.178 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 8.12987). The
  patent means something else, or the number was misread.
- The space after surface 9, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
