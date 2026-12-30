# Miniature camera lens, 3 elements, 3.5 mm, f/2.84

- lens: US8792184B2/example-5
- source: US8792184B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image-capturing
lens". It has 3 elements and 6 aspheric surfaces. The focal length is 3.5 mm at f/2.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 2 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | infinity | -0.23 | air | stop |
| 3 | 1.104 | 0.78 | 1.5691 / 71.3 | element 1, asphere |
| 4 | 1.904 | 0.53 | air | asphere |
| 5 | -97.431 | 0.3 | 1.8136 / 25.7 | element 2, asphere |
| 6 | -87.147 | 0.53 | air | asphere |
| 7 | 5.206 | 0.73 | 1.5831 / 59.4 | element 3, asphere |
| 8 | 2.638 | 0.18 | air | asphere |
| 9 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.1 | 2.5 |  |
| 11 | infinity | 0.5 | 1.4714 / 65.2 |  |
| 12 | infinity | 0.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.21222 | 2.5445E-02 | 5.1251E-02 | -5.9334E-02 | 1.6782E-01 | -5.4255E-02 | -5.9734E-02 | 0 |
| 4 | 5.3302 | 4.0186E-02 | -1.5845E-01 | 5.5845E-01 | 1.1682E-02 | -3.4101E+00 | 5.9938E+00 | 0 |
| 5 | -50 | -1.3696E-01 | 1.0524E-01 | -2.8614E-01 | 7.9964E-02 | -8.2943E-01 | 2.2925E+00 | -1.9808E+00 |
| 6 | 50 | -1.0949E-01 | 9.6865E-02 | -6.8514E-02 | -3.722E-02 | -1.3706E-03 | 9.203E-02 | -5.1516E-02 |
| 7 | -23.734 | -1.7456E-01 | 4.0097E-02 | 1.9614E-03 | 2.5368E-03 | -2.7152E-04 | -5.3792E-04 | 9.3865E-05 |
| 8 | -5.3229 | -1.0922E-01 | 2.5954E-02 | -1.1196E-02 | 2.1171E-03 | 1.5579E-04 | -1.2433E-04 | 1.5264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.09 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.146787). The
  patent means something else, or the number was misread.
