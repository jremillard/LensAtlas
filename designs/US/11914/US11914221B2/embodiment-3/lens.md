# Miniature camera lens, 5 elements, 3.39 mm, f/2.03

- lens: US11914221B2/embodiment-3
- source: US11914221B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2.03
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.39 mm at f/2.03, with a half field of
39.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.224 | air | stop in the patent, stop |
| 2 | 1.34 | 0.508 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.124 | 0.064 | air | 2 in the patent, asphere |
| 4 | -7.448 | 0.23 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 65.904 | 0.245 | air | 4 in the patent, asphere |
| 6 | 16.211 | 0.26 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 10.882 | 0.486 | air | 6 in the patent, asphere |
| 8 | -4.695 | 0.377 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | -1.251 | 0.52 | air | 8 in the patent, asphere |
| 10 | -7.165 | 0.332 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 1.44 | 0.32 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.389 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.23796 | -6.0531E-02 | 4.6574E-01 | -2.5889E+00 | 8.279E+00 | -1.7745E+01 | 2.4129E+01 | -1.9121E+01 |
| 3 | 12.04 | -2.7092E-01 | 6.3312E-01 | -1.8171E+00 | 4.1897E+00 | -5.8474E+00 | 3.1128E+00 | 0 |
| 4 | -88.853 | -2.4855E-01 | 1.7898E+00 | -6.5485E+00 | 1.7401E+01 | -2.759E+01 | 2.236E+01 | -6.8876E+00 |
| 5 | -89.855 | 5.3332E-02 | -8.2091E-01 | 1.4514E+01 | -9.3344E+01 | 3.3739E+02 | -7.3354E+02 | 9.4693E+02 |
| 6 | 48.765 | -5.1426E-02 | -3.3395E+00 | 2.7717E+01 | -1.4207E+02 | 4.4643E+02 | -8.5789E+02 | 9.6651E+02 |
| 7 | 8.1366 | -8.8737E-02 | -4.6571E-01 | 3.8937E-01 | 5.0213E+00 | -2.7104E+01 | 6.6233E+01 | -8.836E+01 |
| 8 | -43.914 | 1.5658E-01 | -5.0942E-01 | 1.121E+00 | -9.6544E-01 | -4.8021E-01 | 1.8112E+00 | -1.655E+00 |
| 9 | -1.1029 | 1.9243E-01 | -1.6433E-01 | 3.5186E-02 | 6.0539E-01 | -9.4884E-01 | 6.2074E-01 | -2.0763E-01 |
| 10 | 11.616 | -3.1322E-01 | 1.9356E-01 | 2.4306E-03 | -1.2186E-01 | 1.252E-01 | -6.1482E-02 | 1.6052E-02 |
| 11 | -8.7998 | -1.8691E-01 | 1.3356E-01 | -5.5302E-02 | -4.6094E-04 | 1.3149E-02 | -6.8721E-03 | 1.6976E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.5458E+00 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -6.6881E+02 | 1.991E+02 |
| 6 | -5.7328E+02 | 1.3327E+02 |
| 7 | 6.2314E+01 | -1.8066E+01 |
| 8 | 6.788E-01 | -1.0623E-01 |
| 9 | 3.5045E-02 | -2.3702E-03 |
| 10 | -2.1427E-03 | 1.1528E-04 |
| 11 | -2.1029E-04 | 1.0448E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.7 deg | 2.91 | mm | 0.0582 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.97053): the table's rays give about 2.97 near 39.7 deg
  against IH 2.91 (2%, edge rays barely trace); coefficients match TABLE 10.
