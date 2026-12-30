# Zoom lens, 5 elements, 5.5 to 10.9 mm, f/2.8 to 5.5

- lens: US7540671B2/example-2
- source: US7540671B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 10.9
- f_number: 2.8 to 5.5
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 5 elements and 4 aspheric surfaces. The focal length is 5.5 to 10.9 mm at
f/2.8 to 5.5, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.8 | 3 | 1.71 | 0.49 | 0.71569 |
| 2 | 7.8 | 4 | not given | 0.76 | 3.03 | 0.73465 |
| 3 | 10.9 | 5.5 | not given | 0.1 | 6.62 | 0.660737 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.55 | air | stop |
| 2 | -2.158 | 0.69 | 1.497 / 81.54 | element 1, asphere |
| 3 | -2.071 | 0.1 | air | asphere |
| 4 | 10.989 | 0.6 | 1.84666 / 23.78 | element 2 |
| 5 | 4.313 | 0.12 | air |  |
| 6 | 4.932 | 1.16 | 1.51633 / 64.14 | element 3 |
| 7 | -2.401 | d7 | air | asphere |
| 8 | -6.483 | 0.62 | 1.84666 / 23.78 | element 4 |
| 9 | -3.958 | 0.79 | air |  |
| 10 | -2.597 | 0.6 | 1.8061 / 40.92 | element 5, asphere |
| 11 | 61.065 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.8439E-02 | 9.11709E-03 | 7.00659E-03 | 0 |
| 3 | -0.894 | -6.81547E-03 | 5.63263E-03 | 5.81608E-03 | 0 |
| 7 | -0.359 | -4.65568E-03 | -1.56716E-03 | 1.86252E-04 | -7.145E-05 |
| 10 | -4.566 | -2.78392E-02 | 4.86515E-03 | -5.40423E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 10.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
