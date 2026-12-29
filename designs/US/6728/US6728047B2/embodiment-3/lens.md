# Camera lens, 4 elements, 5.57 mm, f/2.89

- lens: US6728047B2/embodiment-3
- source: US6728047B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 2.89
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Compact photographing lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 5.57 mm at f/2.89, with a half field of 30.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.245 | 2.36 | 1.48749 / 70.2 | element 1 |
| 2 | -2.493 | 0.56 | 1.84666 / 23.8 | element 2 |
| 3 | -3.799 | 0.51 | air |  |
| 4 | -1.333 | 1.19 | 1.492 / 57 | element 3, asphere |
| 5 | -2.434 | 0.1 | air | asphere |
| 6 | 1.601 | 1.01 | 1.492 / 57 | element 4, asphere |
| 7 | 1.739 | 1.71 | air | asphere |
| 8 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.328969 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -3.28704 | -2.13513E-02 | 1.40901E-02 | -4.72643E-03 | 9.0006E-04 | -7.3214E-05 |
| 5 | -0.0930905 | 1.80019E-02 | 4.78605E-03 | -3.37794E-04 | -4.73613E-05 | 1.35961E-05 |
| 6 | -2.43176 | -7.29037E-04 | -1.23875E-04 | -2.96179E-05 | -3.06137E-09 | 1.67186E-07 |
| 7 | -1.00536 | -2.62706E-02 | 2.53339E-03 | -2.05551E-04 | 6.19328E-06 | -6.07915E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
