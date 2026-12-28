# Miniature camera lens, 6 elements, 3.715 mm, f/2.28

- lens: US11867883B2/embodiment-3
- source: US11867883B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.715
- f_number: 2.28
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 3.715 mm at f/2.28, with a
half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.325 | 0.455 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.198 | 0.08 | air | 2 in the patent, asphere |
| 4 | -57.874 | 0.22 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.069 | 0.24 | air | 4 in the patent, asphere |
| 6 | 4.988 | 0.23 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 3.975 | 0.185 | air | 6 in the patent, asphere |
| 8 | 2.882 | 0.23 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 2.928 | 0.4 | air | 8 in the patent, asphere |
| 10 | 12.081 | 0.35 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -3.147 | 0.432 | air | 10 in the patent, asphere |
| 12 | 5.524 | 0.47 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.225 | 0.2 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.548 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0529 | 4.5464E-02 | 4.1076E-02 | -3.6574E-01 | 1.568E+00 | -3.9864E+00 | 4.4596E+00 | 1.7749E-01 |
| 3 | 26.214 | -9.094E-02 | 2.8163E-01 | -2.3786E+00 | 1.4043E+01 | -5.218E+01 | 1.1805E+02 | -1.5874E+02 |
| 4 | 1.1843 | -3.3029E-03 | 2.3205E-01 | -2.4009E-01 | 1.215E+00 | -7.4586E+00 | 2.3698E+01 | -3.8911E+01 |
| 5 | 25.608 | -4.7833E-03 | 4.9031E-01 | -2.3416E+00 | 1.039E+01 | -3.0654E+01 | 5.7449E+01 | -6.4244E+01 |
| 6 | -36.57 | -1.8072E-01 | 2.3937E-01 | -7.9723E-01 | 1.0932E+00 | -3.0422E+00 | 1.4214E+01 | -3.53E+01 |
| 7 | -16.638 | -2.8667E-01 | 6.9268E-01 | -2.019E+00 | 3.2147E+00 | -2.231E+00 | -2.9958E+00 | 8.6257E+00 |
| 8 | 7.1645 | -4.9316E-01 | 5.243E-01 | -6.9663E-01 | 1.4656E+00 | -6.009E+00 | 1.4804E+01 | -2.0167E+01 |
| 9 | 2.3602 | -4.0298E-01 | 2.0391E-01 | 5.6315E-01 | -2.6587E+00 | 5.2217E+00 | -5.7936E+00 | 3.5979E+00 |
| 10 | -98.228 | 7.8765E-03 | -5.1513E-01 | 1.8209E+00 | -3.7635E+00 | 4.5568E+00 | -3.48E+00 | 1.6399E+00 |
| 11 | -8.0644 | -2.8729E-02 | -1.652E-01 | 8.4365E-01 | -1.4366E+00 | 1.2148E+00 | -5.7426E-01 | 1.5429E-01 |
| 12 | -99.403 | -5.4676E-01 | 5.9708E-01 | -3.7607E-01 | 1.5523E-01 | -4.2894E-02 | 7.8689E-03 | -9.21E-04 |
| 13 | -8.5951 | -2.2081E-01 | 1.9196E-01 | -1.1582E-01 | 4.7427E-02 | -1.3129E-02 | 2.3929E-03 | -2.7429E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.0448E+00 | 3.0981E+00 |
| 3 | 1.1551E+02 | -3.4793E+01 |
| 4 | 3.1632E+01 | -9.969E+00 |
| 5 | 3.9256E+01 | -1.024E+01 |
| 6 | 4.1217E+01 | -1.7929E+01 |
| 7 | -8.1873E+00 | 3.1183E+00 |
| 8 | 1.4011E+01 | -3.9117E+00 |
| 9 | -1.1091E+00 | 1.2177E-01 |
| 10 | -4.2502E-01 | 4.5369E-02 |
| 11 | -2.1903E-02 | 1.2588E-03 |
| 12 | 6.2353E-05 | -1.8608E-06 |
| 13 | 1.7975E-05 | -5.1536E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.715 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 3.28 | mm | 0.0656 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.12239): with the printed data the chief ray at 40 deg
  reaches 3.12 mm, not the nominal IH 3.28.
