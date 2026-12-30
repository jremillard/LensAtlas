# Zoom lens, 14 elements, 29.3 to 102 mm, f/4.6 to 7.65

- lens: US5331463A/embodiment-6
- source: US5331463A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.3 to 102
- f_number: 4.6 to 7.65
- half_field_deg: 36.44 to 11.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 14
elements and one aspheric surface. The focal length is 29.3 to 102 mm at f/4.6 to 7.65, with a half
field of 36.44 to 11.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d22 | d27 |
|---|---|---|---|---|---|---|
| 1 | 29.3 | 4.6 | 36.44 | 1.136 | 15.118 | 9.52227 |
| 2 | 54.52 | not given | not given | 13.805 | 6.87 | 29.465749 |
| 3 | 102 | 7.65 | 11.97 | 20.5 | 0.998 | 67.264687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.5111 | 1.25 | 1.741 / 52.68 | element 1 |
| 2 | -103.1603 | 0.2 | air |  |
| 3 | 51.3114 | 2.65 | 1.53172 / 48.9 | element 2 |
| 4 | 254.0371 | 1.05 | air |  |
| 5 | -148.9276 | 0.85 | 1.834 / 37.16 | element 3 |
| 6 | 27.9011 | 0.3 | air |  |
| 7 | 28.5843 | 4 | 1.65844 / 50.86 | element 4 |
| 8 | 451.3443 | 0.12 | air |  |
| 9 | 47.348 | 4.05 | 1.6583 / 53.44 | element 5 |
| 10 | -73.2687 | d10 | air |  |
| 11 | -192.7657 | 0.5 | 1.7859 / 44.18 | element 6 |
| 12 | 11.311 | 0.6696 | air |  |
| 13 | 21.2161 | 1.998 | 1.7847 / 26.22 | element 7 |
| 14 | -75.8136 | 5.3056 | air |  |
| 15 | infinity | 3.6513 | air | stop |
| 16 | -18.5732 | 2.1356 | 1.59551 / 39.21 | element 8 |
| 17 | -19.91 | 0.5046 | air |  |
| 18 | -31.4506 | 1.5121 | 1.50137 / 56.4 | element 9 |
| 19 | -18.2746 | 0.12 | air |  |
| 20 | 75.5019 | 0.85 | 1.84666 / 23.78 | element 10 |
| 21 | 19.0505 | 3.9996 | 1.60881 / 58.94 | element 11 |
| 22 | -17.4005 | d22 | air |  |
| 23 | -45.2876 | 3 | 1.78472 / 25.71 | element 12 |
| 24 | -18.7253 | 2.6527 | air |  |
| 25 | -12.9546 | 0.1 | 1.52492 / 51.77 | element 13, asphere |
| 26 | -14.05 | 1 | 1.79952 / 42.24 | element 14 |
| 27 | 119.6924 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | 3.7563E-05 | 3.6933E-07 | -2.7582E-09 | 2.4748E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.92 | mm | 0.0357 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 54.52 | mm | 0.218 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 9.52227). The
  patent means something else, or the number was misread.
