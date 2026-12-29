# Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1

- lens: US5327290A/example-35
- source: US5327290A
- example: Example 35, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 77.6
- f_number: 3.6 to 7.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 3 aspheric surfaces. The focal length is 39.3 to 77.6 mm at f/3.6 to 7.1. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 10.281 | 11.376238 |
| 2 | 59.3 | 5.4 | not given | 4.77 | 29.925835 |
| 3 | 77.6 | 7.1 | not given | 2.195 | 47.018089 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.369 | 6.042 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 15.687 | 4.331 | air |  |
| 3 | 36.087 | 4.523 | 1.5168 / 64.2 | element 2 |
| 4 | -12.241 | d4 | air | asphere |
| 5 | -32.917 | 3.134 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -24.92 | 5.963 | air |  |
| 7 | -11.416 | 1.044 | 1.7425 / 52.47 | element 4 |
| 8 | -43.715 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.05906 | -5.9352E-05 | -2.8408E-07 | -7.5442E-09 | 2.2547E-10 | -3.7254E-12 |
| 4 | 0.5368 | 4.2112E-05 | 3.9801E-07 | 3.8496E-09 | 1.4341E-11 | -6.0344E-14 |
| 5 | -0.01683 | 4.613E-05 | -9.5564E-08 | 7.3399E-09 | -5.5232E-11 | 3.5505E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 35 in text.md |
| f_2 | focal length | position 2 | 59.3 | mm | 0.237 | printed | lens table of Example 35 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 35 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
