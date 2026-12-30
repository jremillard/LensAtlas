# Wide-angle lens, 4 elements, 2.35 mm, f/4

- lens: US9459431B2/example-7
- source: US9459431B2
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- f_number: 4
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KONICA MINOLTA, INC. from the patent "Wide angle lens, imaging optical device
and digital equipment". It has 4 elements and 6 aspheric surfaces. The focal length is 2.35 mm at
f/4, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image: surface 8, sphere with the radius -3.0974.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.361 | 0.8 | 1.53048 / 55.7 | element 1, asphere |
| 2 | 1.532 | 0.801 | air | asphere |
| 3 | 2.807 | 0.8 | 1.632 / 23.4 | element 2, asphere |
| 4 | infinity | 1.01 | 1.53048 / 55.7 | element 3 |
| 5 | -1.347 | 0.2 | air | asphere |
| 6 | 18.036 | 0.8 | 1.632 / 23.4 | element 4, asphere |
| 7 | 7 | 1.889 | air | asphere |
| 8 | -3.0974 |  | air | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -13.3828 | -4.7049E-03 | -9.9189E-04 | 3.7935E-04 | -2.9296E-05 | 5.9658E-07 |
| 2 | -0.7959 | -9.8371E-03 | -9.58E-02 | 7.1055E-02 | -2.2167E-02 | 3.3587E-03 |
| 3 | -5.8413 | -1.1438E-01 | 1.0963E-01 | -6.0567E-02 | 8.7072E-03 | 1.9061E-04 |
| 5 | -5.7076 | -4.3935E-01 | 4.4651E-01 | -3.7485E-01 | 5.2554E-01 | -2.775E-01 |
| 6 | -30 | -1.0454E-01 | -1.2268E-02 | 9.35E-02 | -4.9946E-02 | 7.0097E-03 |
| 7 | -30 | -1.2401E-02 | -5.5713E-03 | 4.0929E-03 | -5.8743E-04 | -1.9745E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from surface 7 |  | 1.889 | mm | 0.00756 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints ω = 85, the full angle. The image height is 2.5.
- The image sensor is curved. The patent prints its radius, -3.0974.
