# Zoom lens, 5 elements, 23.18 to 65.14 mm, f/5.9 to 11.5

- lens: US6185049B1/embodiment-10
- source: US6185049B1
- example: Embodiment 10, in text.md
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

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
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
| 1 | 23.18 | 5.9 | not given | 1.807 | 8.238 | 7.833913 |
| 2 | 43.43 | 9 | not given | 6.842 | 3.202 | 24.815948 |
| 3 | 65.14 | 11.5 | not given | 9.08 | 0.965 | 42.607364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.908 | 1 | 1.84666 / 23.83 | element 1 |
| 2 | 126.494 | 0.1 | air |  |
| 3 | 10.346 | 1.999 | 1.522 / 52.2 | element 2 |
| 4 | 46.477 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | 46.512 | 1.05 | 1.522 / 52.2 | element 3, asphere |
| 7 | 23.655 | 1.3 | air | asphere |
| 8 | -10 | 2.3 | 1.6779 / 55.52 | element 4 |
| 9 | -5.646 | d9 | air |  |
| 10 | -11.882 | 1.1 | 1.522 / 52.2 | element 5, asphere |
| 11 | 29.931 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -7.1964299E-04 | -2.1529677E-04 | 2.1194172E-05 | -5.4435238E-06 | 5.9325118E-07 | 0 | 0 |
| 7 | 0 | 8.7786034E-04 | -2.0876181E-04 | 3.7951359E-06 | 1.7891663E-06 | -1.6414559E-07 | 0 | 0 |
| 10 | -10.8199 | -1.0986446E-03 | 3.0840668E-05 | -9.9483928E-07 | 3.5902939E-08 | -9.1606474E-10 | 1.2496043E-11 | -6.7621016E-14 |
| 11 | 0 | -4.0846887E-04 | 4.8209042E-06 | 5.7483747E-08 | -3.104582E-09 | 4.6677494E-11 | -3.2091878E-13 | 8.6090819E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.18 | mm | 0.0927 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 43.43 | mm | 0.174 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 65.14 | mm | 0.261 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
