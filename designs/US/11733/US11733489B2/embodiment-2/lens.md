# Miniature camera lens, 5 elements, 4.35 mm, f/2.1

- lens: US11733489B2/embodiment-2
- source: US11733489B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.1
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece infrared single
wavelength lens system". It has 5 elements and 8 aspheric surfaces. The focal length is 4.35 mm at
f/2.1, with a half field of 38.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.213 | 0.735 | 1.53 / 55.6 | element 1, asphere |
| 2 | 1.22 | 3.176 | air | asphere |
| 3 | infinity | -0.062 | air | stop |
| 4 | 5.198 | 1.472 | 1.53 / 55.6 | element 2, asphere |
| 5 | -2.312 | 0.151 | air | asphere |
| 6 | 11.671 | 0.887 | 1.64 / 22.5 | element 3, asphere |
| 7 | 1.965 | 0.35 | air | asphere |
| 8 | 7.05 | 1.687 | 1.73 / 54.7 | element 4 |
| 9 | -4.152 | 0.04 | air |  |
| 10 | -19.718 | 0.61 | 1.64 / 22.5 | element 5, asphere |
| 11 | 14.493 | 0.873 | air | asphere |
| 12 | infinity | 0.7 | 1.52 / 64.2 |  |
| 13 | infinity | 2.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.55824 | -9.2834E-03 | -9.0986E-04 | 6.4154E-05 | -3.9624E-06 | -1.0785E-07 | 2.0235E-08 | -3.1521E-09 |
| 2 | -0.78883 | 7.5723E-04 | 4.399E-05 | -5.9174E-04 | 4.5262E-04 | -6.251E-05 | -5.3664E-06 | 2.4525E-06 |
| 4 | 5.0117 | 1.1268E-03 | -1.561E-02 | 1.6454E-02 | -1.1033E-02 | 3.8599E-03 | -6.6538E-04 | 3.7018E-05 |
| 5 | -0.68544 | 4.4654E-02 | -2.4191E-02 | 9.684E-03 | -2.8098E-03 | 3.609E-04 | 1.6336E-05 | -8.31E-06 |
| 6 | 32.919 | -1.2536E-02 | -3.3253E-03 | 3.5342E-03 | -1.9882E-03 | 5.8915E-04 | -8.8271E-05 | 4.7717E-06 |
| 7 | -3.743 | -3.0277E-02 | 1.8064E-02 | -6.1945E-03 | 7.8379E-04 | 2.1886E-04 | -8.4886E-05 | 8.0818E-06 |
| 10 | 44.191 | -3.7034E-02 | 3.5902E-03 | -3.619E-04 | 1.1134E-04 | 2.8361E-06 | -3.5154E-06 | 2.0937E-07 |
| 11 | 7.9456 | -2.4001E-02 | 4.3152E-03 | -1.7107E-04 | -3.8276E-05 | 2.2343E-05 | -4.2263E-06 | 2.5103E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.38873). The
  patent means something else, or the number was misread.
