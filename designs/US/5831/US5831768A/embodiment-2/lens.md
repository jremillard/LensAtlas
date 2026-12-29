# Zoom lens, 13 elements, 38.805 to 146.931 mm, f/3.96

- lens: US5831768A/embodiment-2
- source: US5831768A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.805 to 146.931
- f_number: 3.96
- half_field_deg: 29.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of shifting an image". It has 13
elements and one aspheric surface. The focal length is 38.805 to 146.931 mm at f/3.96, with a half
field of 29.06 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8046 | 3.96 | 29.06 | 2.1349 | 4.3337 | 2.5733 | 13.6225 | 9.416531 |
| 2 | 84.7678 | 3.96 | not given | 17.6333 | 2.8045 | 4.1025 | 5.1508 | 33.432093 |
| 3 | 146.9311 | 3.96 | not given | 24.5778 | 1.2553 | 5.6517 | 1.0735 | 62.009177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.1212 | 4.27 | 1.5186 / 69.98 | element 1 |
| 2 | -46.8523 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -76.4097 | d3 | air |  |
| 4 | -37.0295 | 1.13 | 1.79668 / 45.37 | element 3 |
| 5 | 24.7002 | 0.88 | air |  |
| 6 | 19.3306 | 2.888 | 1.78472 / 25.8 | element 4 |
| 7 | -122.816 | 0.927 | air |  |
| 8 | -22.3702 | 1.13 | 1.79668 / 45.37 | element 5 |
| 9 | 5400.1057 | d9 | air |  |
| 10 | -1110.1994 | 1.884 | 1.5186 / 69.98 | element 6 |
| 11 | -21.40936 | d11 | air |  |
| 12 | infinity | 2.512 | air | stop |
| 13 | 35.9674 | 1.884 | 1.51823 / 58.9 | element 7, asphere |
| 14 | 125.5814 | 0.126 | air |  |
| 15 | 29.3767 | 3.767 | 1.5186 / 69.98 | element 8 |
| 16 | -13.8166 | 1.256 | 1.80518 / 25.35 | element 9 |
| 17 | -24.3599 | 0.377 | air |  |
| 18 | -34.7066 | 1.884 | 1.80518 / 25.35 | element 10 |
| 19 | -51.3329 | d19 | air |  |
| 20 | -55.9076 | 3.265 | 1.80518 / 25.35 | element 11 |
| 21 | -17.5684 | 0.166 | air |  |
| 22 | -26.1538 | 1.256 | 1.84042 / 43.35 | element 12 |
| 23 | -83.4784 | 4.229 | air |  |
| 24 | -12.376 | 1.507 | 1.77279 / 49.45 | element 13 |
| 25 | -81.5024 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | -3.1755E-06 | 2.9219E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8046 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.4187 | mm | 0.0377 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.06 deg, position 1 | 15 | mm | 0.3 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 84.7678 | mm | 0.339 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.437 | mm | 0.134 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 146.9311 | mm | 0.588 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.0188 | mm | 0.248 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 21.5437). The
  patent means something else, or the number was misread.
