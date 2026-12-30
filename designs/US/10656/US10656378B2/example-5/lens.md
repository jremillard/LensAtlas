# Wide-angle lens, 5 elements, 0.94 mm, f/2

- lens: US10656378B2/example-5
- source: US10656378B2
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.94
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 0.94 mm at f/2, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5284 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0986 | 1 | 1.744 / 44.72 | element 1 |
| 2 | 2.9092 | 2.7939 | air |  |
| 3 | 28 | 0.53 | 1.535 / 56.16 | element 2, asphere |
| 4 | 1.8 | 0.589 | air | asphere |
| 5 | 7.7274 | 2.0078 | 1.661 / 20.37 | element 3, asphere |
| 6 | infinity | 1.0568 | air | asphere |
| 7 | infinity | 0.2599 | air | stop |
| 8 | 2.1954 | 1.897 | 1.55 / 75.5 | element 4 |
| 9 | -1.7899 | 0.05 | air |  |
| 10 | 13.9835 | 0.5955 | 1.661 / 20.37 | element 5, asphere |
| 11 | 8.4965 | 0.3303 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 1.2509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.56494E-01 | -1.148954E-01 | 3.49747E-02 | -5.667772E-03 | 4.824406E-04 | -1.698716E-05 |
| 4 | -0.08459917 | 3.424019E-01 | -1.653788E-01 | -8.983209E-03 | 1.413531E-02 | -1.918759E-03 | 0 |
| 5 | 0 | 1.402155E-01 | -9.368663E-02 | 1.125311E-01 | -7.114236E-02 | 1.925347E-02 | -1.834013E-03 |
| 6 | 0 | 5.683552E-02 | 2.922295E-02 | -2.340495E-02 | 1.540024E-02 | 0 | 0 |
| 10 | 53.2 | -8.278411E-02 | -7.165862E-02 | 3.903469E-02 | -3.898372E-02 | 0 | 0 |
| 11 | 0 | -3.558933E-02 | -4.555847E-02 | 1.729529E-02 | -4.937456E-03 | 7.998377E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.94 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.25358). The
  patent means something else, or the number was misread.
- The field is the one the patent names for the invention as a whole, not next to the table.
