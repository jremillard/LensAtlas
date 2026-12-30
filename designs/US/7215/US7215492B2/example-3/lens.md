# Optical disc lens or collimator, 4 elements, 4.67 mm, f/3.6

- lens: US7215492B2/example-3
- source: US7215492B2
- example: Example 3, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 3.6
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus, and mobile terminal provided with image pickup apparatus". It has 4 elements
and 6 aspheric surfaces. The focal length is 4.67 mm at f/3.6, with a half field of 3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.335 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.448 | 0.71 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 12.6 | 0.3 | air | asphere |
| 3 | -32.118 | 0.6 | 1.583 / 30 | element 2, asphere |
| 4 | 2.641 | 0.27 | air | conic |
| 5 | 9.147 | 1.08 | 1.5318 / 56 | element 3, conic |
| 6 | -2.862 | 0.67 | air | asphere |
| 7 | 2.253 | 0.75 | 1.583 / 30 | element 4, asphere |
| 8 | 1.437 | 0.6 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.603455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.8342 | -2.2332E-02 | 8.3721E-03 | -1.6592E-02 | 0 | 0 |
| 2 | -9.557 | -1.0911E-02 | 1.4357E-02 | 0 | 0 | 0 |
| 3 | -50 | -1.0136E-01 | 3.6593E-02 | -5.9456E-03 | 0 | 0 |
| 4 | -12.642 | 0 | 0 | 0 | 0 | 0 |
| 5 | 26.976 | 0 | 0 | 0 | 0 | 0 |
| 6 | -1.635 | -3.4754E-02 | 2.109E-02 | -3.9744E-03 | 6.0216E-04 | 1.92E-04 |
| 7 | -7.1983 | -9.5595E-02 | 1.9504E-02 | -2.0038E-03 | -6.3429E-05 | 3.3331E-05 |
| 8 | -4.9565 | -5.4969E-02 | 1.0079E-02 | -1.4012E-03 | 1.0312E-04 | -3.2856E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
