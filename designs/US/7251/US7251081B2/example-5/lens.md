# Zoom lens, 12 elements, 6.78 to 77.6 mm, f/2.6 to 5.4

- lens: US7251081B2/example-5
- source: US7251081B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.78 to 77.6
- f_number: 2.6 to 5.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 6.78 to 77.6 mm at f/2.6 to 5.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.78 | 2.6 | not given | 2.0738 | 23.72235 | 8.3891 | 2.95227 | 1.479688 |
| 2 | 28 | not given | not given | 16.32382 | 8.13082 | 3.70034 | 17.69181 | 1.48005 |
| 3 | 77.6 | 5.4 | not given | 25.17225 | 1.27118 | 2.18059 | 29.46637 | 1.480666 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.0075 | 1.2 | 1.805182 / 25.41 | element 1 |
| 2 | 34.1633 | 3.5 | 1.603001 / 65.42 | element 2 |
| 3 | -428.1467 | 0.1 | air |  |
| 4 | 33.854 | 2.5 | 1.49782 / 82.56 | element 3 |
| 5 | 142.0901 | d5 | air |  |
| 6 | 495.832 | 1 | 1.882997 / 40.76 | element 4 |
| 7 | 10.0959 | 2.8 | air |  |
| 8 | -14.837 | 1 | 1.58913 / 61.14 | element 5 |
| 9 | 12.2952 | 2.3 | 1.808095 / 22.76 | element 6 |
| 10 | -249.3612 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 13.7682 | 2.3 | 1.49782 / 82.56 | element 7 |
| 13 | -30.3672 | 1.3184 | air |  |
| 14 | -12.2059 | 1 | 1.84666 / 23.78 | element 8 |
| 15 | -20.6505 | d15 | air |  |
| 16 | 124.0192 | 2.2 | 1.80432 / 40.87 | element 9 |
| 17 | -16.4504 | 0.1 | air | asphere |
| 18 | 8.1826 | 3.6 | 1.49782 / 82.56 | element 10 |
| 19 | -18.9275 | 1.1 | 1.882997 / 40.76 | element 11 |
| 20 | 8.8897 | d20 | air |  |
| 21 | 16.0881 | 1.7 | 1.49782 / 82.52 | element 12 |
| 22 | 126.975 | 5.55855 | air |  |
| 23 | infinity | 1.6 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 17 | -1.2398 | -1.2277E-07 | -9.868E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.78 | mm | 0.0271 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 6.75113). The
  patent means something else, or the number was misread.
