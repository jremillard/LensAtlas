# Zoom lens, 8 elements, 39 to 136 mm, f/5.3 to 12.9

- lens: US6519093B2/embodiment-2
- source: US6519093B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 136
- f_number: 5.3 to 12.9
- half_field_deg: 28.3 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 39 to 136 mm at f/5.3 to 12.9, with a half field of 28.3 to 9
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.3 | 28.3 | 2.7 | 11.64 | 11.19971 |
| 2 | 70 | 7 | 17 | 1.5 | 4.83 | 42.05622 |
| 3 | 136 | 12.9 | 9 | 0.25 | 1.98 | 87.97605 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.911 | 1.8 | 1.48749 / 70.2 | element 1 |
| 2 | 25.431 | 1.68 | air |  |
| 3 | -22.195 | 1.4 | 1.7432 / 49.3 | element 2 |
| 4 | 88.75 | 1.9 | 1.66836 / 31.4 | element 3 |
| 5 | -88.75 | d5 | air |  |
| 6 | 17.067 | 5.3 | 1.48749 / 70.2 | element 4 |
| 7 | -15.901 | 1.6 | 1.80894 / 27.6 | element 5 |
| 8 | -38.361 | 1.09 | air |  |
| 9 | 166.171 | 3 | 1.73077 / 40.5 | element 6 |
| 10 | -31.123 | 1.02 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -47.686 | 2.8 | 1.58547 / 29.9 | element 7, asphere |
| 13 | -21.576 | 4.13 | air |  |
| 14 | -10.58 | 1.8 | 1.7725 / 49.6 | element 8 |
| 15 | -70.382 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.631E-05 | 1.661E-07 | -6.975E-10 |
| 12 | 0 | 5.211E-05 | 3.105E-07 | 1.071E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the table of coefficients gives the second one to surface 11, which is the plane of the
  stop. In the lens table surface 12 carries the asterisk, so the coefficients stand there.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 76.6652). The
  two printed spaces of this position do not give the printed focal length.
