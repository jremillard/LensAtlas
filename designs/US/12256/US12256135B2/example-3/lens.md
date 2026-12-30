# Camera lens, 6 elements, 12.64 mm, f/2.91

- lens: US12256135B2/example-3
- source: US12256135B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.64
- f_number: 2.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 6 elements and 4 aspheric surfaces. The focal length is 12.64 mm at f/2.91.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.707 | 1.13 | 1.618 / 63.4 | element 1 |
| 2 | 9.145 | 1.07 | air |  |
| 3 | infinity | 0.88 | air | stop |
| 4 | -13.939 | 0.4 | 1.60342 / 38 | element 2 |
| 5 | 4.094 | 1.49 | 1.8515 / 40.8 | element 3 |
| 6 | -10.702 | 0.16 | air |  |
| 7 | -20.317 | 0.92 | 1.6356 / 23.9 | element 4, asphere |
| 8 | 16.176 | 2.24 | air | asphere |
| 9 | -2.684 | 1.11 | 1.6707 / 19.3 | element 5, asphere |
| 10 | -4.213 | 0.07 | air | asphere |
| 11 | 144.002 | 2.21 | 1.90366 / 31.3 | element 6 |
| 12 | -15.708 | 4.177486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -4.18307E-03 | 1.49689E-03 | -8.47348E-04 | 2.67501E-04 | -3.97751E-05 | 2.16051E-06 |
| 8 | 0 | -2.16772E-03 | 5.73321E-04 | -1.35772E-04 | 2.41817E-05 | -1.37987E-06 | -9.50059E-09 |
| 9 | -4.70448 | -2.76003E-02 | 5.61591E-03 | -1.38408E-03 | 2.30576E-04 | -2.32076E-05 | 9.7959E-07 |
| 10 | 0 | 1.2798E-03 | 5.55638E-05 | -5.37022E-06 | 9.26509E-07 | -6.95746E-08 | 2.53834E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.64 | mm | 0.0506 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.19 | mm | 0.0168 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
