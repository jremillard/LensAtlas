# Zoom lens, 5 elements, 23.18 to 65.14 mm, f/5.9 to 11.5

- lens: US6185049B1/embodiment-11
- source: US6185049B1
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.18 to 65.14
- f_number: 5.9 to 11.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 6
aspheric surfaces. The focal length is 23.18 to 65.14 mm at f/5.9 to 11.5. The table gives 3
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
| 1 | 23.18 | 5.9 | not given | 3.011 | 6.827 | 7.781975 |
| 2 | 43.43 | 9 | not given | 7.52 | 2.318 | 24.230214 |
| 3 | 65.14 | 11.5 | not given | 9.496 | 0.342 | 41.525853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100 | 1 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 112.224 | 0.1 | air | asphere |
| 3 | 8.911 | 2.199 | 1.522 / 52.2 | element 2 |
| 4 | 23.5 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | 46.512 | 1.05 | 1.522 / 52.2 | element 3, asphere |
| 7 | 36.208 | 1.479 | air | asphere |
| 8 | -10 | 2.3 | 1.6779 / 55.52 | element 4 |
| 9 | -5.637 | d9 | air |  |
| 10 | -13.931 | 1.5 | 1.522 / 52.2 | element 5, asphere |
| 11 | 18.468 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4986624E-04 | -1.6415063E-06 | 1.2863429E-08 | 1.4141156E-10 | -9.5284569E-12 | 0 | 0 |
| 2 | 0 | 1.6540843E-04 | -1.2668395E-06 | 1.0712934E-08 | 3.1438596E-10 | -1.9454469E-11 | 0 | 0 |
| 6 | 0 | 7.4172425E-06 | -3.9519216E-04 | 6.127924E-05 | -9.0611192E-06 | 5.9325118E-07 | 0 | 0 |
| 7 | 0 | 1.7627198E-03 | -4.741168E-04 | 8.6815508E-05 | -1.1539539E-05 | 6.4087769E-07 | 0 | 0 |
| 10 | -0.0174 | -4.447529E-04 | 1.1112061E-05 | -1.2334648E-06 | 7.6215998E-08 | -2.0244028E-09 | 2.4479064E-11 | -1.0954239E-13 |
| 11 | 0 | -5.5031109E-04 | 3.0921325E-06 | 1.238599E-07 | -3.2350962E-09 | 3.6112675E-11 | -2.1846265E-13 | 6.0374073E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.18 | mm | 0.0927 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 43.43 | mm | 0.174 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 65.14 | mm | 0.261 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
