# Zoom lens, 9 elements, 8.24 to 23.3 mm, f/2.89 to 5.2

- lens: US7508599B2/example-6
- source: US7508599B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.24 to 23.3
- f_number: 2.89 to 5.2
- half_field_deg: 29.2 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system with wavelength selecting device".
It has 9 elements and one aspheric surface. The focal length is 8.24 to 23.3 mm at f/2.89 to 5.2,
with a half field of 29.2 to 10.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 8.24 | 2.89 | 29.2 | 18.66993 | 6.81587 | 5.326479 |
| 2 | 23.3 | 5.2 | 10.8 | 2.42097 | 22.95625 | 5.326246 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.9747 | 2 | 1.64 / 60.21 | element 1 |
| 2 | -68.982 | 0.1 | air |  |
| 3 | 100.0798 | 1 | 1.835 / 42.97 | element 2 |
| 4 | 8.8788 | 3.2 | air |  |
| 5 | -99.6193 | 1 | 1.5168 / 64.2 | element 3 |
| 6 | 26.1734 | 0.6 | air |  |
| 7 | 14.2994 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 36.0022 | d8 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 15.6122 | 1.8 | 1.60602 / 57.44 | element 5, asphere |
| 11 | -31.6056 | 0.1 | air |  |
| 12 | 6.5431 | 3 | 1.6779 / 55.52 | element 6 |
| 13 | 13.371 | 0.9 | 1.84666 / 23.78 | element 7 |
| 14 | 4.7498 | 1.1 | air |  |
| 15 | 579.5187 | 1.3 | 1.64 / 60.21 | element 8 |
| 16 | -38.5526 | d16 | air |  |
| 17 | 24.722 | 2.6 | 1.48749 / 70.45 | element 9 |
| 18 | -22.2994 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.6443 | -1.043E-04 | 3.2666E-07 | -6.3441E-08 | 1.0256E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.24 | mm | 0.033 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.32665 | mm | 0.0213 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.2 deg, position 1 | 4.42 | mm | 0.0884 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 23.3 | mm | 0.0932 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.32665 | mm | 0.0213 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
