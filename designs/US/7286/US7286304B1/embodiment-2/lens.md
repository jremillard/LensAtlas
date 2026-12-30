# Zoom lens, 13 elements, 1 to 14.105 mm, f/2.86 to 4.61

- lens: US7286304B1/embodiment-2
- source: US7286304B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 1 to 14.105
- f_number: 2.86 to 4.61
- half_field_deg: 35.84 to 2.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and imaging
apparatus". It has 13 elements and 4 aspheric surfaces. The focal length is 1 to 14.105 mm at f/2.86
to 4.61, with a half field of 35.84 to 2.71 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d14 | d17 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.86 | 35.835 | 0.171 | 4.539 | 1.605 | 1.778 | 0.449 | 0.177654 |
| 2 | 1.977 | 3.26 | 18.055 | 1.701 | 2.518 | 1.319 | 1.223 | 1.611 | 0.177584 |
| 3 | 3.86 | 3.64 | 9.005 | 3.114 | 1.34 | 1.158 | 0.697 | 2.661 | 0.177703 |
| 4 | 7.395 | 3.7 | 5.19 | 4.452 | 0.693 | 1.075 | 0.776 | 2.733 | 0.177452 |
| 5 | 14.105 | 4.61 | 2.71 | 5.121 | 0.571 | 0.285 | 3.296 | 1.74 | 0.179327 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.5467 | 0.276 | 1.90366 / 31.1 | element 1 |
| 2 | 5.5755 | 1.065 | 1.497 / 81.6 | element 2 |
| 3 | -48.9373 | 0.038 | air |  |
| 4 | 4.8926 | 0.75 | 1.603 / 65.5 | element 3 |
| 5 | 20.8886 | d5 | air |  |
| 6 | 11.1408 | 0.133 | 1.883 / 40.8 | element 4 |
| 7 | 1.4287 | 0.951 | air | asphere |
| 8 | -3.2164 | 0.114 | 1.48749 / 70.4 | element 5 |
| 9 | 2.0242 | 0.42 | 1.84666 / 23.8 | element 6 |
| 10 | 7.4083 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 4.179 | 0.552 | 1.6935 / 53.3 | element 7, asphere |
| 13 | -2.6765 | 0.114 | 1.7552 / 27.5 | element 8 |
| 14 | -6.1128 | d14 | air |  |
| 15 | -5.4223 | 0.27 | 1.58313 / 59.5 | element 9, asphere |
| 16 | -1.8453 | 0.076 | 1.90366 / 31.1 | element 10 |
| 17 | -2.496 | d17 | air |  |
| 18 | 23.8024 | 0.095 | 1.883 / 40.8 | element 11 |
| 19 | 2.8536 | 0.285 | air |  |
| 20 | 2.3608 | 0.666 | 1.58313 / 59.5 | element 12, asphere |
| 21 | -2.4097 | 0.095 | 1.84666 / 23.8 | element 13 |
| 22 | -4.0464 | 1.776 | air |  |
| 23 | infinity | 0.152 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.95289E-03 | 9.96592E-04 | -4.52079E-03 | 3.4816E-03 |
| 12 | 0 | -6.91555E-03 | 3.84528E-03 | -5.98708E-03 | 3.29867E-03 |
| 15 | 0 | -6.79746E-03 | -1.11337E-03 | 1.90339E-03 | -1.18063E-03 |
| 20 | 0 | -1.11597E-02 | 3.18369E-03 | -3.71284E-03 | 1.16364E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.977 | mm | 0.00791 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 3.86 | mm | 0.0154 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 7.395 | mm | 0.0296 | printed | lens table of Embodiment 2 in text.md |
| f_5 | focal length | position 5 | 14.105 | mm | 0.0564 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
