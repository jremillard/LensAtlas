# Zoom lens, 4 elements, 2.901 to 5.903 mm, f/2.9 to 5.9

- lens: US6040949A/embodiment-3
- source: US6040949A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.901 to 5.903
- f_number: 2.9 to 5.9
- half_field_deg: 34.6 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simple wide-angle zoom lens". It has 4
elements and 2 aspheric surfaces. The focal length is 2.901 to 5.903 mm at f/2.9 to 5.9, with a half
field of 34.6 to 18.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 7.737 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|---|
| 1 | 2.901 | 2.9 | 34.6 | 15.468 | 1.9525 | 2.512847 |
| 2 | 4.938 | 4.94 | 22.1 | 10.072 | 7.8448 | 2.016132 |
| 3 | 5.903 | 5.9 | 18.7 | 8.3036 | 9.1097 | 2.519671 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.795 | 1.2 | 1.49023 / 57.6 | element 1, asphere |
| 2 | 3.3527 | d2 | air |  |
| 3 | 9.5827 | 2.7187 | 1.49023 / 57.6 | element 2, asphere |
| 4 | -8.875 | d4 | air |  |
| 5 | 7.1408 | 3 | 1.62299 / 58.1 | element 3 |
| 6 | -5.2573 | 0.9375 | 1.84667 / 23.8 | element 4 |
| 7 | -224.732 | 2 | air |  |
| 8 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 41.42987 | 4.8703E-04 | 2.5363E-05 | -3.0906E-07 | 4.543E-10 |
| 3 | -5.93953 | 8.2217E-05 | 7.7353E-05 | -6.5852E-06 | 1.8539E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.901 | mm | 0.0116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.5124 | mm | 0.01 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 4.938 | mm | 0.0198 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.0161 | mm | 0.00806 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 5.903 | mm | 0.0236 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.5196 | mm | 0.0101 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints one distance from surface 2 to the stop, 7.737, and does not say for which
  position.
- **Corrected misprint:** the aspheric term A10 of surface 3 is 1.8539E-07, not -1.8539E-07; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 3.3, 7.7, 8, 186; at position 2 4.1, 4.7, 5.1, 6.2; at position 3
  4.3, 4.4, 4.3, 3.9 micrometers (rms radius); with the printed value they are 3.5, 28, 189, 934;
  4.1, 4.7, 5, 6; 4.3, 4.4, 4.3, 3.9. No other single wrong digit, sign or power of ten in the table
  does as well, and the printed focal lengths don't depend on this value.
