# Camera lens, 8 elements, 1.26 mm, f/2.4

- lens: US9989732B1/embodiment-1
- source: US9989732B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 2.4
- half_field_deg: 117.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 8
elements and 8 aspheric surfaces. The focal length is 1.26 mm at f/2.4, with a half field of 117.5
degrees.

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
- Half field: 117.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.84 | 2.27 | 1.95 / 18 | element 1 |
| 2 | 6.61 | 3.4 | air |  |
| 3 | 40.018 | 0.55 | 1.59 / 61.2 | element 2, asphere |
| 4 | 2.366 | 1.79 | air | asphere |
| 5 | -3.91 | 0.5 | 1.62 / 63.7 | element 3, asphere |
| 6 | 3.265 | 0.39 | air | asphere |
| 7 | 5.1 | 3.15 | 1.85 / 23.8 | element 4 |
| 8 | -11.87 | 0.08 | air |  |
| 9 | infinity | 0.02 | air | stop |
| 10 | 3.165 | 1.31 | 1.5 / 81.1 | element 5, asphere |
| 11 | -4.954 | 0.1 | air | asphere |
| 12 | 3.72 | 1.76 | 1.5 / 81.6 | element 6 |
| 13 | -2.05 | 0.5 | 1.85 / 23.8 | element 7 |
| 14 | 4.62 | 0.28 | air |  |
| 15 | 3.667 | 1.43 | 1.8 / 40.9 | element 8, asphere |
| 16 | -7.154 | 0.1 | air | asphere |
| 17 | infinity | 0.5 | 1.52 / 64.2 |  |
| 18 | infinity | 1.377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -78.023 | 3.72E-04 | 7.56E-05 | -8.14E-07 | -2.17E-07 | 6.6E-09 | 1.53E-10 | -5.31E-12 |
| 4 | -0.262 | -3.53E-03 | 9.32E-04 | -7.58E-05 | -8.15E-05 | 2.18E-05 | 1.68E-06 | -4.53E-07 |
| 5 | -0.7 | 1.11E-03 | 4.46E-04 | 5.64E-05 | 7.57E-07 | -2.3E-06 | -3.35E-07 | 0 |
| 6 | 0.864 | 1.38E-02 | -4.55E-04 | 1.13E-03 | -3.41E-04 | 3.12E-05 | -3.49E-06 | 0 |
| 10 | 0.665 | 2.5E-03 | -1.3E-03 | 3.22E-03 | -1.79E-03 | 4.83E-04 | -7.32E-05 | 0 |
| 11 | -11.248 | -3.32E-03 | 1.04E-03 | 1.33E-03 | -3.34E-04 | 6.45E-04 | -2.58E-04 | 0 |
| 15 | 0.246 | -9.7E-03 | 1.87E-03 | -1.83E-04 | 2.87E-05 | -9.54E-06 | 1.26E-06 | -5.63E-08 |
| 16 | -3.296 | 2.32E-03 | 8.48E-04 | 1.19E-04 | 3.19E-05 | -1.27E-05 | 3.16E-07 | 5.62E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.25298). The
  patent means something else, or the number was misread.
- The field was added in the second check from the text of the patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 3, 4, 5, 6, 10, 11, 15 and 16 were missing or had been read wrongly.
