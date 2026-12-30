# Wide-angle lens, 5 elements, 0.93 mm, f/2

- lens: US10656378B2/example-1
- source: US10656378B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.93
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 0.93 mm at f/2, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5334 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0636 | 1 | 1.744 / 44.72 | element 1 |
| 2 | 2.8886 | 2.9813 | air |  |
| 3 | 28 | 0.5 | 1.544 / 55.86 | element 2, asphere |
| 4 | 1.8 | 0.287 | air | asphere |
| 5 | 7.4239 | 2.0713 | 1.661 / 20.37 | element 3, asphere |
| 6 | 30.5101 | 1.0668 | air | asphere |
| 7 | infinity | 0.3597 | air | stop |
| 8 | 2.0779 | 1.691 | 1.553 / 71.68 | element 4 |
| 9 | -1.7978 | 0.05 | air |  |
| 10 | -1657.81 | 0.773 | 1.661 / 20.37 | element 5, asphere |
| 11 | 27.3866 | 0.3302 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 1.2488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.548087E-03 | -1.771412E-02 | 8.041703E-03 | -1.646977E-03 | 1.647444E-04 | -6.491633E-06 |
| 4 | -10.4 | 2.336991E-01 | -9.614101E-02 | 1.168752E-02 | 0 | 0 | 0 |
| 5 | 0 | 1.11954E-01 | 5.558553E-03 | -1.555787E-02 | 2.861995E-03 | -2E-16 | 0 |
| 6 | 0 | 1.003553E-01 | -1.645894E-02 | 2.440992E-02 | 0 | 0 | 0 |
| 10 | 0 | -4.806784E-02 | -1.172421E-01 | 1.129415E-01 | -8.265675E-02 | 0 | 0 |
| 11 | 0 | 2.241104E-03 | -3.769237E-02 | 1.371282E-02 | -7.167589E-03 | 1.537473E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.93 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.25106). The
  patent means something else, or the number was misread.
- The field is the one the patent names for the invention as a whole, not next to the table.
