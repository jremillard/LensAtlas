# Zoom lens, 8 elements, 10.3 to 26.2 mm, f/2.7

- lens: US5315438A/example-8
- source: US5315438A
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 26.2
- f_number: 2.7
- half_field_deg: 22.2 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 10.3 to 26.2 mm at f/2.7, with a half field of 22.2 to 9.1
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.7 | 22.2 | 1.017 | 0.8 | 9.836 | 1.16006 |
| 2 | 16.5 | 2.7 | 14.3 | 5.988 | 1.906 | 3.759 | 1.160077 |
| 3 | 26.2 | 2.7 | 9.1 | 9.853 | 0.8 | 1 | 1.160289 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3276 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 12.533 | 0.2331 | air |  |
| 3 | 13.0337 | 4.3794 | 1.6968 / 56.49 | element 2 |
| 4 | 972.9636 | d4 | air |  |
| 5 | 288.8612 | 0.7 | 1.6968 / 56.49 | element 3 |
| 6 | 10.9586 | 1.4672 | air |  |
| 7 | -19.1585 | 0.7 | 1.617 / 62.79 | element 4 |
| 8 | 13.4611 | d8 | air |  |
| 9 | 21.4719 | 1.6 | 1.84666 / 23.78 | element 5 |
| 10 | 105.6096 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 6.4715 | 3.5836 | 1.72 / 50.25 | element 6, asphere |
| 13 | -14.2085 | 0.3286 | air |  |
| 14 | 11.588 | 0.8 | 1.80518 / 25.43 | element 7 |
| 15 | 3.9376 | 1.2725 | air |  |
| 16 | 15 | 2.0547 | 1.6935 / 53.23 | element 8 |
| 17 | -157.4456 | 4.1674 | air | asphere |
| 18 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 19 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -7.7726E-04 | -1.0124E-05 | -2.6498E-07 |
| 17 | 0 | -7.2595E-04 | 1.6787E-05 | -6.225E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 16.5 | mm | 0.066 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 26.2 | mm | 0.105 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 16.5947). The
  printed focal length of the middle position is probably rounded or nominal.
