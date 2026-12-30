# Camera lens, 3 elements, 4.3 mm, f/4

- lens: US7035023B2/example-6
- source: US7035023B2
- example: Example 6, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 4
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements and 5
aspheric surfaces. The focal length is 4.3 mm at f/4, with a half field of 29.7 degrees.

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
- Half field: 29.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 7 | 1.3 | 1.80572 / 40.9 | element 1, asphere |
| 3 | -1.491 | 0.35 | air | asphere |
| 4 | -0.752 | 0.9 | 1.8331 / 24.1 | element 2, asphere |
| 5 | -2.196 | 0.59 | air | asphere |
| 6 | 3.434 | 1.3 | 1.5094 / 56 | element 3, asphere |
| 7 | 94.939 | 0.93 | air |  |
| 8 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.2 | air |  |
| 10 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.559416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -19.8829 | -2.94376E-02 | -2.28908E-01 | 6.4959E-01 | -7.86874E-01 |
| 3 | -7.14362 | -2.55662E-01 | 2.0903E-01 | -1.26093E-01 | 1.26205E-02 |
| 4 | -1.87028 | 2.82005E-02 | 5.98744E-02 | -5.4601E-03 | -5.24608E-02 |
| 5 | -4.39021 | 6.36128E-02 | 5.74008E-03 | 1.00085E-04 | -2.76199E-03 |
| 6 | -4.01555 | -9.87994E-04 | -9.88041E-04 | 3.84284E-04 | -4.43128E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
