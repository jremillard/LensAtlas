# Optical disc lens or collimator, 4 elements, 4.64 mm, f/3.2

- lens: US7215492B2/example-2
- source: US7215492B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.64
- f_number: 3.2
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus, and mobile terminal provided with image pickup apparatus". It has 4 elements
and 6 aspheric surfaces. The focal length is 4.64 mm at f/3.2, with a half field of 3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.521 | 0.73 | 1.58913 / 61.2 | element 1, asphere |
| 2 | -32.328 | 0.73 | air | asphere |
| 3 | -10.204 | 0.68 | 1.583 / 30 | element 2, asphere |
| 4 | 3.166 | 0.27 | air | conic |
| 5 | 10.407 | 1.81 | 1.5318 / 56 | element 3, conic |
| 6 | -1.263 | 0.1 | air | asphere |
| 7 | 2.854 | 0.75 | 1.583 / 30 | element 4, asphere |
| 8 | 1.022 | 1 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.655829 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 6.048 | -2.3202E-02 | 1.5183E-02 | -1.4985E-02 | 0 | 0 |
| 2 | 50 | -6.9514E-03 | 1.8138E-02 | 0 | 0 | 0 |
| 3 | 50 | -5.4124E-02 | 1.9003E-02 | 4.1615E-03 | 0 | 0 |
| 4 | -16.561 | 0 | 0 | 0 | 0 | 0 |
| 5 | 20.025 | 0 | 0 | 0 | 0 | 0 |
| 6 | -3.5143 | -5.3921E-02 | 1.7254E-02 | -3.8568E-03 | 5.7881E-04 | -8.7763E-06 |
| 7 | -2.1331 | -8.2782E-02 | 1.8921E-02 | -2.1964E-03 | 6.8121E-05 | 4.4022E-06 |
| 8 | -3.9004 | -4.889E-02 | 9.9901E-03 | -1.2833E-03 | 7.7385E-05 | -1.7338E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.64 | mm | 0.0186 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.66 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
