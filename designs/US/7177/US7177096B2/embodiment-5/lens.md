# Zoom lens, 5 elements, 4.50 to 10.50 mm, f/3.5 to 5.3

- lens: US7177096B2/embodiment-5
- source: US7177096B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.50 to 10.50
- f_number: 3.5 to 5.3
- half_field_deg: 36.1 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.50 to 10.50 mm at f/3.5 to 5.3, with a half field of 36.1
to 15.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.50 | 3.5 | 36.1 | 5.96 | 4.6 | 1.062232 |
| 2 | 7.00 | 4.3 | 23 | 2.46 | 6.41 | 1.056659 |
| 3 | 10.50 | 5.3 | 15.5 | 0.36 | 8.94 | 1.049974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.521 | 0.6 | 1.775 / 42.9 | element 1 |
| 2 | 3.448 | 1.12 | air |  |
| 3 | 8.666 | 0.85 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 33.933 | d4 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 3.417 | 1.29 | 1.80661 / 46.5 | element 3, asphere |
| 7 | 50 | 1.06 | 1.834 / 28.1 | element 4 |
| 8 | 2.739 | 1.4 | 1.66626 / 55.2 | element 5 |
| 9 | 20.949 | d9 | air | asphere |
| 10 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -0.00097801 | -0.00023469 |
| 4 | 0 | -0.0022414 | -0.00028013 |
| 6 | 0 | -0.00026377 | 4e-05 |
| 9 | 0 | 0.0097742 | 0.002 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50 | mm | 0.018 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 10.50 | mm | 0.042 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.06 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.06 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.06 | mm | 0.013 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.3 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
