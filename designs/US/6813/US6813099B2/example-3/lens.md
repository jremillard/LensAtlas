# Miniature camera lens, 4 elements, 5.309 mm, f/2.88

- lens: US6813099B2/example-3
- source: US6813099B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.309
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image pickup lens, image pickup unit
and portable terminal". It has 4 elements and 6 aspheric surfaces. The focal length is 5.309 mm at
f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.227 | 1.27 | 1.6968 / 55.5 | element 1 |
| 2 | -87.05 | 0.44 | air |  |
| 3 | -3.364 | 1.4 | 1.525 / 56 | element 2, asphere |
| 4 | -1.626 | 0.35 | air | asphere |
| 5 | -1.021 | 0.9 | 1.583 / 30 | element 3, asphere |
| 6 | -2.147 | 0.1 | air | asphere |
| 7 | 2.462 | 1.1 | 1.525 / 56 | element 4, asphere |
| 8 | 2.283 | 1 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.508379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -3.6947 | -2.00408E-02 | 5.93561E-03 | 5.22016E-04 | -2.38137E-04 | 0 |
| 4 | -0.846375 | -2.02564E-02 | 1.62756E-02 | -4.14965E-03 | 6.66591E-04 | 0 |
| 5 | -0.81056 | 6.3171E-02 | 4.1453E-04 | 4.3047E-03 | -2.3821E-03 | 3.813E-04 |
| 6 | -0.46969 | 1.5016E-02 | 9.944E-03 | -2.3305E-03 | 3.9258E-04 | -2.8634E-05 |
| 7 | -8.06986 | -1.22203E-02 | -1.10253E-03 | 2.97022E-04 | -1.61617E-05 | -1.33104E-06 |
| 8 | -4.9542 | -1.49047E-02 | 7.29589E-04 | -2.84963E-04 | 4.02284E-05 | -2.14994E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.309 | mm | 0.0212 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.511 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
