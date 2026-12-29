# Miniature camera lens, 4 elements, 5.57 mm, f/2.08

- lens: US6728047B2/embodiment-2
- source: US6728047B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 2.08
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Compact photographing lens". It has 4
elements and 5 aspheric surfaces. The focal length is 5.57 mm at f/2.08, with a half field of 30.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.41 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.67 | 2.53 | 1.6935 / 53.2 | element 1, asphere |
| 2 | -3.979 | 0.5 | 1.84666 / 23.8 | element 2 |
| 3 | -19.768 | 0.72 | air |  |
| 4 | -1.791 | 1.16 | 1.492 / 57 | element 3, asphere |
| 5 | -1.847 | 0.15 | air | asphere |
| 6 | 2.085 | 1.1 | 1.492 / 57 | element 4, asphere |
| 7 | 1.689 | 1.49 | air | asphere |
| 8 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.348396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.21832 | -2.48444E-04 | -8.09353E-05 | -3.51579E-05 | 0 |
| 4 | -4.61235 | -2.05741E-02 | 8.22552E-03 | -5.77396E-04 | 8.45855E-07 |
| 5 | -0.95113 | 1.95794E-02 | -1.29789E-03 | 6.06428E-04 | -3.48617E-05 |
| 6 | -3.91138 | -5.5552E-04 | -4.9999E-04 | 9.67272E-06 | -2.66025E-06 |
| 7 | -3.84222 | -2.852E-03 | 1.64492E-04 | -6.64256E-05 | 2.40727E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
