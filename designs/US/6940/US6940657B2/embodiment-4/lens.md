# Zoom lens, 6 elements, 28.94 to 96.65 mm, f/4.9 to 13.6

- lens: US6940657B2/embodiment-4
- source: US6940657B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.94 to 96.65
- f_number: 4.9 to 13.6
- half_field_deg: 36.35 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.94 to 96.65 mm at f/4.9 to 13.6, with a half field of 36.35 to 12.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 28.94 | 4.9 | 36.35 | 1.01 | 8.65 | 8.010204 |
| 2 | 52.91 | 8.3 | 21.84 | 5.12 | 4.13 | 25.680058 |
| 3 | 96.65 | 13.6 | 12.5 | 11.02 | 1.22 | 54.141158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.804 | 1 | 1.7847 / 26.29 | element 1 |
| 2 | -45.235 | 0.15 | air |  |
| 3 | 27.068 | 2.86 | 1.51742 / 52.43 | element 2 |
| 4 | -26.5957 | d4 | air |  |
| 5 | infinity | 3 | air | stop |
| 6 | -13.144 | 3.56 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -12.254 | 0.29 | air |  |
| 8 | -20.399 | 3.54 | 1.56883 / 56.36 | element 4 |
| 9 | -9.55 | d9 | air |  |
| 10 | -331.76 | 2.35 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -162 | 3.26 | air | asphere |
| 12 | -12.141 | 1.5 | 1.788 / 47.37 | element 6 |
| 13 | 479.737 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.5393 | -2.4205E-04 | -6.2724E-06 | 2.7182E-07 | -1.1754E-08 |
| 10 | 0 | -5.9701E-05 | -2.4651E-07 | 8.1006E-09 | 1.8527E-11 |
| 11 | 0 | -1.6433E-04 | 1.9935E-08 | -3.9685E-09 | 7.245E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.94 | mm | 0.116 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 52.91 | mm | 0.212 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 96.65 | mm | 0.387 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
