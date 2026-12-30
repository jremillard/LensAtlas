# Zoom lens, 14 elements, 6 to 117 mm, f/2.88 to 4.9

- lens: US7489451B2/example-5
- source: US7489451B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 117
- f_number: 2.88 to 4.9
- half_field_deg: 13.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking lens system and image
capturing apparatus". It has 14 elements and 3 aspheric surfaces. The focal length is 6 to 117 mm at
f/2.88 to 4.9, with a half field of 13.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 13.741 | 1 | 31.482 | 4.78 | 7.751 | 0.997284 |
| 2 | 26.5 | 4 | not given | 28.202 | 7.12 | 12.754 | 14.07 | 0.994898 |
| 3 | 117 | 4.9 | not given | 50.891 | 1.149 | 40.179 | 1.287 | 0.986431 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.263 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 45.347 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 45.347 | 4.992 | 1.497 / 81.61 | element 3 |
| 4 | -574.326 | 1.044 | air |  |
| 5 | 47.758 | 4.095 | 1.58913 / 61.25 | element 4 |
| 6 | 79.399 | d6 | air |  |
| 7 | 37.682 | 1.5 | 1.834 / 37.34 | element 5 |
| 8 | 8.819 | 6.021 | air |  |
| 9 | -20.677 | 1.209 | 1.497 / 81.61 | element 6 |
| 10 | 13.479 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 13.479 | 2.769 | 1.84666 / 23.78 | element 8 |
| 12 | 55.128 | d12 | air |  |
| 13 | infinity | 2.12 | air | stop |
| 14 | 8.124 | 2.622 | 1.53048 / 55.72 | element 9, asphere |
| 15 | 46.77 | 1.75 | air |  |
| 16 | 15.646 | 0.892 | 1.84666 / 23.78 | element 10 |
| 17 | 8.111 | 1.53 | air |  |
| 18 | 20.237 | 1.952 | 1.497 / 81.61 | element 11 |
| 19 | -32.104 | d19 | air |  |
| 20 | 12.844 | 2.455 | 1.53048 / 55.72 | element 12, asphere |
| 21 | 125.441 | 0.01 | 1.514 / 42.83 | element 13 |
| 22 | 125.441 | 1.2 | 1.62017 / 24.01 | element 14 |
| 23 | 32.666 | d23 | air | asphere |
| 24 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -1.3682746E-04 | -7.2457285E-07 | -8.7262517E-08 | 3.3174754E-09 | -6.0857073E-11 |
| 20 | 0 | 2.6498358E-05 | -8.0216661E-06 | 4.7464775E-07 | -8.9457829E-09 | 0 |
| 23 | 0 | 8.4078718E-05 | -1.1462763E-05 | 6.7249678E-07 | -1.0297467E-08 | 1.1715768E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 117 | mm | 0.468 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
