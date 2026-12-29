# Zoom lens, 4 elements, 2.876 to 5.316 mm, f/2.88 to 5.32

- lens: US6040949A/embodiment-1
- source: US6040949A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.876 to 5.316
- f_number: 2.88 to 5.32
- half_field_deg: 34.8 to 20.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simple wide-angle zoom lens". It has 4
elements and 2 aspheric surfaces. The focal length is 2.876 to 5.316 mm at f/2.88 to 5.32, with a
half field of 34.8 to 20.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 6.8692 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|---|
| 1 | 2.876 | 2.88 | 34.8 | 13.0662 | 1.3312 | 2.583915 |
| 2 | 4.565 | 4.57 | 23.7 | 8.9158 | 5.8626 | 2.215757 |
| 3 | 5.316 | 5.32 | 20.6 | 7.6056 | 6.8048 | 2.597625 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.9297 | 1.2 | 1.49023 / 57.6 | element 1, asphere |
| 2 | 2.9621 | d2 | air |  |
| 3 | 8.2617 | 2.7187 | 1.49023 / 57.6 | element 2, asphere |
| 4 | -8.0046 | d4 | air |  |
| 5 | 8.0488 | 3 | 1.62299 / 58.1 | element 3 |
| 6 | -4.4082 | 0.9375 | 1.84667 / 23.8 | element 4 |
| 7 | -39.2988 | 2 | air |  |
| 8 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.519965 | 7.6154E-04 | 2.5363E-05 | 7.9919E-09 | 1.73E-12 |
| 3 | -5.939529 | 7.28E-04 | -5.504E-06 | -4.9095E-08 | -2.21E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.876 | mm | 0.0115 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.5839 | mm | 0.0103 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.565 | mm | 0.0183 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.2158 | mm | 0.00886 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 5.316 | mm | 0.0213 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.5976 | mm | 0.0104 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints one distance from surface 2 to the stop, 6.8692, and does not say for which
  position.
