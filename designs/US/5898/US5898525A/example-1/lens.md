# Zoom lens, 11 elements, 7.85 to 62.8 mm, f/2.82

- lens: US5898525A/example-1
- source: US5898525A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.85 to 62.8
- f_number: 2.82
- half_field_deg: 13.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "Zoom lens with long back focus". It has 11 elements and 2 aspheric
surfaces. The focal length is 7.85 to 62.8 mm at f/2.82, with a half field of 13.42 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.85 | 2.82 | 13.42 | 1 | 6.5 | 27 | 17.04789 | 13.419662 |
| 2 | 15.7 | 2.89 | not given | 9.92095 | 14 | 10.57905 | 11.56013 | 18.905794 |
| 3 | 62.8 | 2.82 | not given | 22.90002 | 8.60227 | 2.99771 | 14.20316 | 16.264485 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.4877 | 1.5 | 1.860741 / 23.01 | element 1 |
| 2 | 37.9615 | 8 | 1.603001 / 65.42 | element 2 |
| 3 | -235.8323 | 0.5 | air |  |
| 4 | 30.5625 | 5.7452 | 1.6968 / 55.6 | element 3 |
| 5 | 88.5963 | d5 | air |  |
| 6 | -87.2833 | 1.2 | 1.58913 / 61.09 | element 4, asphere |
| 7 | 8.9513 | d7 | air |  |
| 8 | -24.2898 | 1.5 | 1.723421 / 37.9 | element 5 |
| 9 | 10.0575 | 3.4086 | 1.860741 / 23.01 | element 6 |
| 10 | 70.4631 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 18.3247 | 3.1652 | 1.5168 / 64.1 | element 7 |
| 13 | -21.1803 | 2 | air |  |
| 14 | -14.7684 | 2 | 1.723421 / 37.9 | element 8 |
| 15 | -34.2152 | d15 | air |  |
| 16 | 21.2261 | 5.9965 | 1.5168 / 64.1 | element 9 |
| 17 | -59.9723 | 0.1042 | air | asphere |
| 18 | 25.183 | 4.9944 | 1.5168 / 64.1 | element 10 |
| 19 | -18.9683 | 2.5 | 1.860741 / 23.01 | element 11 |
| 20 | -136.6006 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.3249E-05 | 2.7525E-08 | -1.2317E-09 | 3.2298E-12 |
| 17 | 0 | 2.9747E-05 | -7.2779E-08 | -7.6127E-11 | 5.3172E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.85 | mm | 0.0314 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.41951 | mm | 0.0537 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.7 | mm | 0.0628 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.90563 | mm | 0.0756 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 62.8 | mm | 0.251 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.26424 | mm | 0.0651 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
