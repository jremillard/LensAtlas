# Zoom lens, 7 elements, 39.142 to 101.933 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-11
- source: US5576891A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.142 to 101.933
- f_number: 4.6 to 9.2
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.142 to 101.933 mm at f/4.6 to 9.2, with a half field of
28.3 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.142 | 4.6 | 28.3 | 16.63 | 7.572274 |
| 2 | 63.148 | not given | not given | 7.91 | 32.508972 |
| 3 | 101.933 | 9.2 | 12 | 2.5 | 72.797831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.447 | 2 | 1.62004 / 36.3 | element 1 |
| 2 | 33.175 | 1.97 | air |  |
| 3 | -17.03 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 30.802 | 5 | 1.58913 / 61.25 | element 3 |
| 5 | -21.081 | 0.1 | air | asphere |
| 6 | 41.541 | 3.86 | 1.48749 / 70.44 | element 4 |
| 7 | -16.225 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -44.247 | 2.91 | 1.7859 / 43.93 | element 5 |
| 10 | -19.618 | 2.3 | air |  |
| 11 | -18.011 | 1.5 | 1.713 / 53.94 | element 6 |
| 12 | -348.067 | 3.82 | air |  |
| 13 | -16.013 | 1.5 | 1.48749 / 70.44 | element 7 |
| 14 | -44.083 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.05781 | 7.50334E-06 | 1.53114E-07 | 1.82387E-09 | 4.51137E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.142 | mm | 0.157 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 63.148 | mm | 0.253 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 101.933 | mm | 0.408 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed aspheric terms of surface 5 the picture is blurred at the longest focal length.
  It is sharp with an A10 ten times smaller, but also with other single changes, so the printed
  values stay.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
