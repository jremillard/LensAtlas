# Miniature camera lens, 3 elements, 2.83 mm, f/2.88

- lens: US7602560B2/example-1
- source: US7602560B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.83 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.07 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.75.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.914 | 0.65 | 1.58913 / 61.2 | element 1, asphere |
| 2 | 1.53 | 0.26 | air | asphere |
| 3 | 47.235 | 0.5 | 1.80518 / 25.4 | element 2, asphere |
| 4 | 2.897 | 0.25 | air | asphere |
| 5 | 1.343 | 0.8 | 1.58913 / 61.2 | element 3, asphere |
| 6 | 1.934 | 0.3 | air | asphere |
| 7 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.186631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6.6053 | 1.1065E+00 | -2.7779E+00 | 9.5382E+00 | -2.0583E+01 | 2.1053E+01 |
| 2 | 6.3943 | -1.206E-01 | 8.871E-01 | -7.2317E+00 | 2.6998E+01 | -4.8299E+01 |
| 3 | 30 | -3.8566E-01 | 7.8652E-01 | -1.5453E+00 | -1.4492E+00 | 1.063E+00 |
| 4 | -24.984 | -5.3309E-01 | 1.4921E+00 | -2.3345E+00 | 1.9748E+00 | -7.1316E-01 |
| 5 | -11.971 | -2.4891E-01 | 1.4648E-01 | -1.2947E-02 | -1.1046E-02 | 2.2871E-03 |
| 6 | -18.355 | -8.5743E-02 | -2.4501E-02 | 1.6543E-02 | -5.474E-03 | 9.0511E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.18 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.186631). The
  patent means something else, or the number was misread.
- Stop: the patent lists the diaphragm first, 0.07 mm behind the vertex of surface 1. The number is
  negative because of that.
- Field: half of the image diagonal 2Y = 3.5 mm that the table prints.
