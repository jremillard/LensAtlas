# Zoom lens, 6 elements, 6.47 to 18.45 mm, f/2.5 to 4.64

- lens: US7453651B2/embodiment-15
- source: US7453651B2
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.47 to 18.45
- f_number: 2.5 to 4.64
- half_field_deg: 36.3 to 13.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 4 aspheric surfaces. The focal length is 6.47 to 18.45 mm at f/2.5 to 4.64, with
a half field of 36.3 to 13.69 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.47 | 2.5 | 36.305 | 16.24 | 8.49 | 1.04 | 0.495462 |
| 2 | 10.93 | 3.26 | 22.58 | 6.7 | 11.75 | 1.61 | 0.511879 |
| 3 | 18.45 | 4.64 | 13.685 | 1.66 | 13.03 | 7 | 0.513577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.147 | 0.72 | 1.85049 / 40.21 | element 1, asphere |
| 2 | 5.434 | 2.92 | air | asphere |
| 3 | 11.603 | 1.41 | 1.92286 / 20.88 | element 2 |
| 4 | 25.413 | d4 | air |  |
| 5 | 5.668 | 2.44 | 1.63246 / 63.8 | element 3, asphere |
| 6 | -13.663 | 1.32 | air | asphere |
| 7 | -23.369 | 0.52 | 2.0816 / 30.38 | element 4 |
| 8 | 6.542 | 1.11 | air |  |
| 9 | 13.88 | 1.67 | 1.51742 / 52.16 | element 5 |
| 10 | -6.132 | d10 | air |  |
| 11 | -6.976 | 1.2 | 1.75211 / 25.05 | element 6 |
| 12 | -8.992 | d12 | air |  |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.49405E-04 | -2.2654E-05 | 1.20574E-06 | -3.0417E-08 | 2.88131E-10 |
| 2 | 0 | -3.07168E-04 | -2.26485E-05 | -5.65463E-07 | 6.2815E-08 | -2.46064E-09 |
| 5 | 0 | -4.26336E-04 | -2.05869E-06 | -1.54057E-07 | 0 | 0 |
| 6 | 0 | 8.14466E-04 | -6.04587E-06 | 8.46598E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.47 | mm | 0.0259 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 10.93 | mm | 0.0437 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 18.45 | mm | 0.0738 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
