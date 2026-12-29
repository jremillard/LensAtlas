# Zoom lens, 12 elements, 9.36 to 69 mm, f/2.88 to 4.07

- lens: US6721105B2/example-2
- source: US6721105B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.36 to 69
- f_number: 2.88 to 4.07
- half_field_deg: 32.51 to 4.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 9.36 to 69 mm at f/2.88 to 4.07, with a half field of 32.51
to 4.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.36 | 2.88 | 32.51 | 2.05413 | 28.67091 | 4.09762 | 5.73479 | 5.17856 | 1.000021 |
| 2 | 27 | 3.77 | 11.75 | 14.04899 | 11.47892 | 1.20272 | 17.94303 | 5.17856 | 1.000136 |
| 3 | 69 | 4.07 | 4.64 | 25.13447 | 0.3 | 1.00557 | 21.88218 | 5.17356 | 1.005255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.6667 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 37.988 | 4.5 | 1.755 / 52.32 | element 2 |
| 3 | -824.1852 | 0.1 | air |  |
| 4 | 34.0886 | 3.3 | 1.497 / 81.61 | element 3 |
| 5 | 105.6423 | d5 | air |  |
| 6 | -59.1801 | 0.95 | 1.7725 / 49.61 | element 4, asphere |
| 7 | 10.497 | 4 | air |  |
| 8 | -22.0824 | 0.8 | 1.6968 / 55.52 | element 5 |
| 9 | 68.0177 | 0.1 | air |  |
| 10 | 27.7359 | 2.45 | 1.84666 / 23.78 | element 6 |
| 11 | -72.9332 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 15.1627 | 2.35 | 1.497 / 81.61 | element 7 |
| 14 | -30.7859 | 0.1 | air |  |
| 15 | 14.1059 | 3.5 | 1.58913 / 61.18 | element 8 |
| 16 | 29.7859 | 2.75 | air |  |
| 17 | -16.9676 | 0.8 | 1.83481 / 42.72 | element 9 |
| 18 | 25 | d18 | air |  |
| 19 | -57.6997 | 0.8 | 1.84666 / 23.78 | element 10 |
| 20 | 42.5657 | 0.1 | air |  |
| 21 | 22.1806 | 4.15 | 1.58913 / 61.18 | element 11, asphere |
| 22 | -11.9098 | d22 | air |  |
| 23 | 20.1476 | 2 | 1.48749 / 70.24 | element 12 |
| 24 | 112.4017 | d24 | air |  |
| 25 | infinity | 2.76 | 1.5168 / 64.1 |  |
| 26 | infinity | 4 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10 | 5.0238E-05 | -2.1825E-07 | 1.3113E-09 | -4.1676E-12 |
| 21 | 3.5188 | -2.2332E-04 | 6.1982E-07 | -1.3118E-09 | -8.1686E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.36 | mm | 0.0374 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 27 | mm | 0.108 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 69 | mm | 0.276 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
