# Zoom lens, 5 elements, 4 to 7.6 mm, f/2.33 to 3.17

- lens: US6621642B2/example-5
- source: US6621642B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 7.6
- f_number: 2.33 to 3.17
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 5 elements and 4
aspheric surfaces. The focal length is 4 to 7.6 mm at f/2.33 to 3.17. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4 | 2.33 | not given | 9.395 | 2.61 | 1.655793 |
| 2 | 7.6 | 3.17 | not given | 3.158 | 6.724 | 1.659881 |
| 3 | 11.5 | 4.1 | not given | 0.8 | 11.204 | 1.665325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.955 | 1 | 1.522 / 52.2 | element 1, asphere |
| 2 | 3.882 | 1.783 | air |  |
| 3 | 7.244 | 1.223 | 1.84506 / 23.66 | element 2, asphere |
| 4 | 14.492 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 4.804 | 3.998 | 1.7545 / 51.57 | element 3 |
| 7 | -6.783 | 1.301 | 1.84506 / 23.66 | element 4 |
| 8 | 23.12 | d8 | air | asphere |
| 9 | -93.799 | 2.187 | 1.522 / 52.2 | element 5 |
| 10 | -7.186 | 0.649 | air | asphere |
| 11 | infinity | 2 | 1.5168 / 64.2 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.8324E-03 | -1.4462E-04 | 5.9416E-06 | -1.2027E-07 |
| 3 | 0 | -3.9633E-04 | 6.7696E-05 | -3.9694E-06 | 3.1518E-07 |
| 8 | 0 | 3.3928E-03 | -5.397E-05 | 1.2971E-04 | -1.4008E-05 |
| 10 | 0 | 2.4389E-03 | -2.6132E-04 | 3.1874E-05 | -1.6323E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 11.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
