# Zoom lens, 6 elements, 7.73 to 22.25 mm, f/2.79 to 5.26

- lens: US7663809B2/embodiment-1
- source: US7663809B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 22.25
- f_number: 2.79 to 5.26
- half_field_deg: 32.2 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Digital Imaging Co., Ltd. from the patent "Compact zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 7.73 to 22.25 mm at f/2.79 to 5.26, with a
half field of 32.2 to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.79 | 32.205 | 14.41 | 5.53 | 4.22 | 0.941357 |
| 2 | 14.42 | 4 | 17.985 | 5.49 | 13.57 | 2.46 | 0.947647 |
| 3 | 22.25 | 5.26 | 11.845 | 1.09 | 20.41 | 1.9 | 0.952567 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 1 | 1.8047 / 40.9 | element 1, asphere |
| 2 | 6.956 | 1.88 | air | asphere |
| 3 | 10.872 | 1.96 | 1.84666 / 23.8 | element 2 |
| 4 | 30.711 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 6.365 | 2.04 | 1.58332 / 59.1 | element 3, asphere |
| 7 | -25.596 | 0.15 | air | asphere |
| 8 | 16.784 | 1.75 | 1.883 / 40.8 | element 4 |
| 9 | -6.434 | 0.91 | 1.68893 / 31.2 | element 5 |
| 10 | 4.273 | d10 | air |  |
| 11 | 26.416 | 2.05 | 1.57965 / 61.6 | element 6 |
| 12 | -22.234 | d12 | air |  |
| 13 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -150 | -5.15E-05 | 5.05E-06 | -9.65E-08 | 6.88E-10 |
| 2 | -1 | 8.34E-05 | 9.68E-06 | -1.61E-07 | 1.42E-09 |
| 6 | -1 | -1.4E-04 | -3.17E-06 | 3.24E-07 | -1.37E-08 |
| 7 | -14.7733 | 2.89E-04 | 6.05E-06 | 6.3E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14.42 | mm | 0.0577 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 22.25 | mm | 0.089 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
