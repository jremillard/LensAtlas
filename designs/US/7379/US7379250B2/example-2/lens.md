# Zoom lens, 10 elements, 5.944 to 16.941 mm, f/2.793 to 5.1

- lens: US7379250B2/example-2
- source: US7379250B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.944 to 16.941
- f_number: 2.793 to 5.1
- half_field_deg: 38.417 to 14.434
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system and
image-taking apparatus". It has 10 elements and 5 aspheric surfaces. The focal length is 5.944 to
16.941 mm at f/2.793 to 5.1, with a half field of 38.417 to 14.434 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.944 | 2.793 | 38.4175 | 12.795 | 1.323 | 1.616 | 1.011887 |
| 2 | 10.046 | 3.843 | 23.886 | 6.723 | 1.807 | 7.204 | 0.947754 |
| 3 | 16.941 | 5.1 | 14.4335 | 1 | 6.706 | 8.028 | 0.883047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 376.911 | 0.7 | 1.7725 / 49.36 | element 1 |
| 2 | 5.332 | 2.287 | air | asphere |
| 3 | infinity | 6.542 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 21.767 | 0.6 | 1.48749 / 70.45 | element 2 |
| 6 | 12.173 | 1.016 | 1.84666 / 23.78 | element 3 |
| 7 | 30.068 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 9.074 | 1.861 | 1.58144 / 40.89 | element 4 |
| 10 | -35.865 | 0.1 | air |  |
| 11 | 7.153 | 3.004 | 1.497 / 81.61 | element 5 |
| 12 | -18.373 | 0.7 | 1.84666 / 23.78 | element 6 |
| 13 | 9.611 | 1.806 | air |  |
| 14 | 19.498 | 2.027 | 1.53048 / 55.72 | element 7, asphere |
| 15 | -107.612 | d15 | air | asphere |
| 16 | -99.708 | 1.29 | 1.883 / 40.8 | element 8 |
| 17 | 5.555 | 2.423 | 1.69895 / 30.05 | element 9 |
| 18 | 61.897 | d18 | air |  |
| 19 | 29.943 | 2.422 | 1.53048 / 55.72 | element 10, asphere |
| 20 | -12.994 | 2.656 | air | asphere |
| 21 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | -7.83481E-08 | 1.59274E-09 |
| 14 | 0 | -7.20084E-04 | 1.75554E-05 | -2.2357E-06 | 1.04389E-07 | 0 |
| 15 | 0 | 5.08982E-04 | 2.74951E-05 | -5.03057E-09 | 5.08518E-08 | 0 |
| 19 | 0 | -1.74601E-04 | 1.17498E-06 | -4.94404E-08 | 0 | 0 |
| 20 | 0 | 1.2698E-04 | -5.04572E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.944 | mm | 0.0238 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.046 | mm | 0.0402 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.941 | mm | 0.0678 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
- **Doubtful:** the text of the patent prints only A10 and A12 for surface 2; A4, A6 and A8 are
  missing there, although the other aspheric surfaces have them. With the printed terms the image of
  a point is 0.01 to 0.04 mm wide per mm of focal length. The table keeps the printed numbers.
