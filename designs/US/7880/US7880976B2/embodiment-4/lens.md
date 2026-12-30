# Zoom lens, 6 elements, 36.1 to 70.39 mm, f/3.89 to 5.85

- lens: US7880976B2/embodiment-4
- source: US7880976B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 70.39
- f_number: 3.89 to 5.85
- half_field_deg: 30.9 to 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 6 elements and 3 aspheric surfaces. The focal length is 36.1 to 70.39 mm at f/3.89 to
5.85, with a half field of 30.9 to 17.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 |
|---|---|---|---|---|---|
| 1 | 36.1 | 3.89 | 30.9 | 24 | 47.929971 |
| 2 | 54.15 | 4.9 | 21.8 | 9.99 | 62.752699 |
| 3 | 70.39 | 5.85 | 17.1 | 3.52 | 76.100606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4280.532 | 1.3 | 1.97 / 40 | element 1 |
| 2 | 21.673 | 0.1 | 1.62524 / 25.2 | element 2 |
| 3 | 18.51 | 5.03 | air | asphere |
| 4 | 29.704 | 2.6 | 1.9211 / 22.4 | element 3 |
| 5 | 92.96 | d5 | air | asphere |
| 6 | infinity | 0.5 | air | stop |
| 7 | 17.964 | 3.8 | 1.6968 / 55.5 | element 4 |
| 8 | -55.175 | 3 | air |  |
| 9 | -30.992 | 5 | 1.84666 / 23.8 | element 5 |
| 10 | 89.999 | 5.14 | air |  |
| 11 | 110.771 | 2.8 | 1.58144 / 40.8 | element 6 |
| 12 | -131.839 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.133867 | -2.02846E-05 | 2.11427E-08 | -1.51817E-10 | -1.98018E-12 |
| 5 | 0 | 4.13664E-06 | -1.2488E-08 | 1.88973E-11 | 1.22899E-12 |
| 12 | 0 | 5.35064E-05 | -2.09562E-07 | 1.25943E-08 | -1.25794E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 54.15 | mm | 0.217 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 70.39 | mm | 0.282 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
