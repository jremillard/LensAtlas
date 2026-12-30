# Wide-angle lens, 8 elements, 3.64 mm, f/2.72

- lens: US11675153B2/table-1
- source: US11675153B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.72
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Lens assembly". It has 8 elements and 4
aspheric surfaces. The focal length is 3.64 mm at f/2.72, with a half field of 69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.27 | 0.8 | 1.73 / 54.67 | element 1 |
| 2 | 5.59 | 2.71 | air |  |
| 3 | -199.1 | 0.8 | 1.67 / 54.78 | element 2, asphere |
| 4 | 4.9 | 1.78 | air | asphere |
| 5 | 8.73 | 2.29 | 2 / 29.13 | element 3 |
| 6 | infinity | 0.72 | air |  |
| 7 | -7.37 | 3 | 1.5 / 81.61 | element 4 |
| 8 | -10.29 | 0.81 | air |  |
| 9 | infinity | 0.54 | air | stop |
| 10 | 10.44 | 2.36 | 1.6 / 65.46 | element 5 |
| 11 | -3.88 | 0.5 | 1.72 / 29.51 | element 6 |
| 12 | -17.9 | 0.1 | air |  |
| 13 | 8.21 | 2.3 | 1.5 / 81.61 | element 7 |
| 14 | -10.33 | 2.88 | air |  |
| 15 | -30.34 | 2.53 | 1.81 / 40.65 | element 8, asphere |
| 16 | -79.04 | 0.1 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.14 |  |
| 18 | infinity | 0.78 | air |  |
| 19 | infinity | 0.5 | 1.52 / 54.49 |  |
| 20 | infinity | 0.83 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 | A11 | A13 | A15 |
|---|---|---|---|---|---|---|---|---|
| 3 | 46.7 | 1.05E-02 | -1.74E-03 | 2.15E-04 | -1.96E-05 | 1.24E-06 | -5.33E-08 | 1.47E-09 |
| 4 | 0.46 | 1.04E-02 | -1.58E-03 | 1.66E-05 | 4.14E-05 | -9.56E-06 | 1.1E-06 | -7.24E-08 |
| 15 | 22.85 | -4.45E-03 | -4.74E-05 | -6.13E-05 | 1.37E-05 | -1.64E-06 | 9.67E-08 | -2.16E-09 |
| 16 | -15.93 | -3.41E-04 | -2.31E-04 | 1.61E-05 | -7.73E-07 | 1.78E-08 | -2.04E-11 | -3.7E-12 |

| surface | A17 | A19 |
|---|---|---|
| 3 | -2.33E-11 | 1.62E-13 |
| 4 | 2.61E-09 | -4E-11 |
| 15 | 0 | 0 |
| 16 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | lens table of Table 1 in text.md |
| ih | image height of the chief ray, magnitude | 69.0 deg | 5.15 | mm | 0.103 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.66904), `ih`
  (calculated 5.32432). The patent means something else, or the number was misread.
