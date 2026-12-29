# Zoom lens, 9 elements, 7 to 28 mm, f/2.8

- lens: US5157550A/embodiment-22
- source: US5157550A
- example: Embodiment 22, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 28
- f_number: 2.8
- half_field_deg: 31.15 to 7.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 7 to 28 mm at f/2.8, with a half field of 31.15 to 7.75
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 31.15 | 27.991 | 0.8 | 0.8 | 13.006505 |
| 2 | 14 | 2.8 | not given | 8.728 | 10.083 | 10.78 | 13.006282 |
| 3 | 28 | 2.8 | 7.75 | 0.5 | 0.5 | 28.591 | 13.006584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.765 | 1.1 | 1.6968 / 56.49 | element 1 |
| 2 | 11.508 | 4 | air | asphere |
| 3 | -21.9263 | 1.1 | 1.6968 / 56.49 | element 2 |
| 4 | 17454.2482 | 0.7 | air |  |
| 5 | 329.6909 | 1.7818 | 1.80518 / 25.43 | element 3 |
| 6 | -65.4528 | d6 | air |  |
| 7 | 55.6324 | 2.4 | 1.72916 / 54.68 | element 4 |
| 8 | -65.1509 | d8 | air |  |
| 9 | 23.9611 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 13.3441 | 5.2 | 1.6968 / 56.49 | element 6 |
| 11 | -104.0234 | d11 | air |  |
| 12 | infinity | 1.6 | air | stop |
| 13 | -5.4348 | 1.3133 | 1.72916 / 54.68 | element 7 |
| 14 | -6.3666 | 3.5178 | air |  |
| 15 | 12.9207 | 0.8 | 1.7847 / 26.22 | element 8, asphere |
| 16 | 5.9133 | 0.95 | air |  |
| 17 | 9.8846 | 2.3498 | 1.7725 / 49.66 | element 9 |
| 18 | -30.7105 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.2926E-05 | 1.8308E-07 | -3.4804E-09 |
| 15 | 0 | 3.6432E-04 | 5.71E-06 | 3.2459E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 22 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.15 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.87248). The
  patent means something else, or the number was misread.
