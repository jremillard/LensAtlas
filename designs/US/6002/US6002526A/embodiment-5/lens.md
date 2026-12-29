# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5

- lens: US6002526A/embodiment-5
- source: US6002526A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 178
- f_number: 4.12 to 9.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 6
aspheric surfaces. The focal length is 39.1 to 178 mm at f/4.12 to 9.5. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | not given | 3.24 | 9 | 24.339 | 7.849894 |
| 2 | 87.3 | 7 | not given | 19.24 | 6.867 | 10.741 | 38.56268 |
| 3 | 178 | 9.5 | not given | 36.24 | 1.388 | 2.5 | 74.237556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.314 | 2.5 | 1.84666 / 23.82 | element 1 |
| 2 | 24.37 | 0.5 | air | asphere |
| 3 | 27.548 | 4.803 | 1.5168 / 64.2 | element 2 |
| 4 | 640.381 | d4 | air |  |
| 5 | -53.447 | 1.7 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.4 | air |  |
| 7 | 13.812 | 4.5 | 1.78472 / 25.75 | element 4 |
| 8 | 83.179 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.7 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 21.427 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 13.712 | 0.3 | air |  |
| 14 | 14.36 | 4.706 | 1.51728 / 69.43 | element 6 |
| 15 | -21.848 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -91.233 | 4.5 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -26.641 | 3.5 | air | asphere |
| 19 | -14.378 | 1.2 | 1.744 / 44.93 | element 8 |
| 20 | 130.803 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.0486E-06 | 1.3352E-08 | -2.0956E-10 | 1.2744E-12 | -2.8614E-15 |
| 5 | 0 | 1.5438E-05 | -8.5441E-09 | 3.852E-10 | -1.7754E-12 | -2.7882E-15 |
| 8 | 0 | 2.7189E-05 | 1.0225E-08 | 2.2886E-09 | -1.1306E-11 | -2.9531E-14 |
| 15 | 0 | 9.3563E-06 | 4.1482E-07 | -1.7017E-08 | 2.2823E-10 | -4.608E-14 |
| 17 | 0 | 6.064E-06 | -1.0928E-07 | 3.5619E-09 | -1.7088E-11 | -9.951E-15 |
| 18 | 0 | -1.6264E-05 | -1.3371E-07 | 1.8474E-09 | 5.6204E-12 | -9.9199E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
