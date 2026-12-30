# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.8

- lens: US7920341B2/example-2
- source: US7920341B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.8
- half_field_deg: 38.7 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 12 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/3.6 to 5.8, with a half field of 38.7 to 14.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 38.7 | 32.66 | 2.36 | 11.42 | 38.127137 |
| 2 | 35.4 | 5.3 | 21.75 | 10.01 | 7.71 | 6.06 | 55.664141 |
| 3 | 53.4 | 5.8 | 14.7 | 2.53 | 11.94 | 1.83 | 74.765556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.5513 | 1.9 | 1.49782 / 82.6 | element 1 |
| 2 | 15.6014 | 0.17 | 1.55389 / 38.1 | element 2 |
| 3 | 13.3 | 10 | air | asphere |
| 4 | -133.5569 | 1.5 | 1.62299 / 58.2 | element 3 |
| 5 | 42.8613 | 1.1 | air |  |
| 6 | 31.7364 | 3.1 | 1.78472 / 25.7 | element 4 |
| 7 | 69.7743 | d7 | air |  |
| 8 | 47.0699 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 23.168 | 4.3 | 1.51823 / 58.9 | element 6 |
| 10 | -33.5773 | 0.1 | air |  |
| 11 | 21.1854 | 1.8 | 1.51823 / 58.9 | element 7 |
| 12 | 68.7047 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -28.6176 | 2.75 | 1.883 / 40.8 | element 8 |
| 15 | -16.0039 | 0.8 | 1.603 / 65.5 | element 9 |
| 16 | 60.5383 | 5.5 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | infinity | 3.2 | 1.51742 / 52.3 | element 10 |
| 19 | -29.7894 | 0.1 | air |  |
| 20 | 87.8028 | 5.7 | 1.52249 / 59.7 | element 11 |
| 21 | -17.252 | 1.3 | 1.85026 / 32.4 | element 12 |
| 22 | -54.2138 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.0 | 2.6205E-05 | 5.9408E-08 | -4.881E-11 | 7.6103E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.1 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 14 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 35.4 | mm | 0.142 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.7 | mm | 0.223 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.7 | mm | 0.299 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 for the conical coefficient of surface 3, which would be a sphere by its own
  formula. With a sphere the lens is far from sharp at every position, even on the axis; with a
  parabola (conical coefficient 0, K = -1) it is sharp over the whole field at every position, and
  the image height at the printed field is right. The parabola is used here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
