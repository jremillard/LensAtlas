# Zoom lens, 5 elements, 23.2 to 87.8 mm, f/5.65 to 10.75

- lens: US6185049B1/embodiment-1
- source: US6185049B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 87.8
- f_number: 5.65 to 10.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 23.2 to 87.8 mm at f/5.65 to 10.75. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 23.2 | 5.65 | not given | 1.3 | 6.61 | 9.008397 |
| 2 | 43.8 | 7.4 | not given | 5.51 | 3.28 | 24.236117 |
| 3 | 87.8 | 10.75 | not given | 7.97 | 1.08 | 56.414144 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.44 | 0.8 | 1.739071 / 39.84 | element 1 |
| 2 | -35.294 | 0.1 | air |  |
| 3 | 15.442 | 1.68 | 1.48749 / 70.44 | element 2 |
| 4 | -20.778 | d4 | air |  |
| 5 | infinity | 1.39 | air | stop |
| 6 | -7.074 | 0.8 | 1.500265 / 65.88 | element 3 |
| 7 | -10.818 | 1.9 | air |  |
| 8 | 52.773 | 3.5 | 1.48749 / 70.44 | element 4, asphere |
| 9 | -7.134 | d9 | air | asphere |
| 10 | -10.116 | 1 | 1.527381 / 65.33 | element 5, asphere |
| 11 | 17.197 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.07526E-04 | 2.67429E-06 | -4.51586E-07 | 1.26442E-08 | -3.08881E-10 |
| 9 | 0 | 3.11796E-04 | 2.94967E-06 | -4.5511E-07 | 1.87649E-08 | -3.67084E-10 |
| 10 | 0.407 | -6.48991E-05 | -2.52187E-06 | 3.72485E-07 | -1.06582E-08 | 1.0933E-10 |
| 11 | 0 | -5.04042E-04 | 7.53848E-06 | -7.65779E-08 | 3.46654E-10 | -1.8958E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 87.8 | mm | 0.351 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
