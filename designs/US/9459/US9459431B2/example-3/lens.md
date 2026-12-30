# Wide-angle lens, 4 elements, 2.241 mm, f/4

- lens: US9459431B2/example-3
- source: US9459431B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.241
- f_number: 4
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KONICA MINOLTA, INC. from the patent "Wide angle lens, imaging optical device
and digital equipment". It has 4 elements and 6 aspheric surfaces. The focal length is 2.241 mm at
f/4, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image: surface 8, sphere with the radius -7.144.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9743 | 0.8 | 1.53048 / 55.7 | element 1, asphere |
| 2 | 1.309 | 0.8918 | air | asphere |
| 3 | 2.8298 | 0.8 | 1.53048 / 55.7 | element 2, asphere |
| 4 | infinity | 1.0391 | 1.53048 / 55.7 | element 3 |
| 5 | -1.4752 | 0.2 | air | asphere |
| 6 | 2.5485 | 0.8 | 1.632 / 23.4 | element 4, asphere |
| 7 | 2.2141 | 1.4999 | air | asphere |
| 8 | -7.144 |  | air | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.48666 | -1.033E-02 | -9E-04 | 2.9E-04 | -1.41E-05 | 3.82E-08 |
| 2 | -0.64063 | -2.123E-02 | -9.567E-02 | 6.4153E-02 | -2.325E-02 | 3.66E-03 |
| 3 | 1.454033 | -1.2575E-01 | -6.248E-02 | 1.05835E-01 | -5.905E-02 | -1.35E-10 |
| 5 | -1.55905 | -3.0333E-01 | -5.131E-02 | 6.40072E-01 | -4.416E-01 | 1.73E-10 |
| 6 | -25.4191 | -1.1908E-01 | -5.718E-02 | 1.19009E-01 | -5.171E-02 | 4.44E-03 |
| 7 | -4.56782 | -4.369E-02 | -9.95E-03 | 9.81E-03 | -2.39E-03 | 1.43E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.241 | mm | 0.00896 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from surface 7 |  | 1.4999 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints ω = 85, the full angle. The image height is 2.5.
- The image sensor is curved. The patent prints its radius, -7.144.
