# Miniature camera lens, 5 elements, 4.23 mm

- lens: US9279957B2/example-2
- source: US9279957B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.23
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.329 | air | stop |
| 2 | 1.13267 | 0.598 | 1.5434 / 56.04 | element 1, asphere |
| 3 | 261.35856 | 0.058 | air | asphere |
| 4 | -24.28652 | 0.2 | 1.63551 / 23.9 | element 2, asphere |
| 5 | 3.08695 | 0.249 | air | asphere |
| 6 | -4.71522 | 0.71 | 1.63551 / 23.9 | element 3, asphere |
| 7 | -5.40306 | 0.277 | air | asphere |
| 8 | -1.4692 | 0.342 | 1.5434 / 56.04 | element 4, asphere |
| 9 | -1.36496 | 0.558 | air | asphere |
| 10 | 31.17972 | 0.312 | 1.5434 / 56.04 | element 5, asphere |
| 11 | 2.22683 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.8039625 | 3.2419356E-01 | -1.5263307E-01 | 1.7557493E-01 | -4.0496896E-02 | -1.9482308E-02 | 3.3120131E-02 |
| 3 | -2.8439549 | 6.7036389E-02 | 6.3669727E-02 | -1.7213129E-01 | 1.9725783E-01 | -3.54805E-01 | 3.2643492E-01 |
| 4 | -10.8171198 | 1.5166971E-01 | 8.9169351E-03 | 1.3902602E-01 | -7.1105789E-01 | 8.0972407E-01 | -2.3243392E-02 |
| 5 | 6.1695083 | 1.1110231E-01 | 2.1270293E-01 | 5.790757E-03 | -3.4191808E-01 | 3.1246773E-01 | 2.209492E+00 |
| 6 | -5.7791782 | -1.0704893E-01 | -4.3433343E-02 | 2.1641744E-01 | -2.6261512E-01 | -5.6542589E-01 | 0 |
| 7 | -10.2275791 | -4.1792103E-02 | -3.6285513E-02 | 1.3643041E-01 | -5.4657167E-02 | 1.0719305E-03 | 0 |
| 8 | -0.59653102 | 2.2771633E-02 | 4.5548573E-02 | -1.5725047E-01 | 2.0386033E-01 | -9.9158165E-02 | 2.5065669E-02 |
| 9 | -3.0251511 | 4.7820241E-02 | 5.3515218E-02 | -7.7167322E-02 | 3.9134775E-02 | -9.2206177E-03 | 7.0112394E-04 |
| 10 | -10.9984367 | -7.0612037E-02 | 3.5601421E-02 | -1.0770954E-02 | 2.1452429E-03 | -2.4378785E-04 | 1.1627667E-05 |
| 11 | -10.9999986 | -8.4541891E-02 | 3.4821211E-02 | -1.0955812E-02 | 2.1033674E-03 | -2.1903636E-04 | 9.4020312E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
