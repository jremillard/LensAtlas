# Miniature camera lens, 5 elements, 4.252 mm

- lens: US9279957B2/example-1
- source: US9279957B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.252
- f_number: 2.4
- half_field_deg: 34.0
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 11 aspheric surfaces. The focal length is 4.252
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.334 | air | stop |
| 2 | 1.18899 | 0.571 | 1.5434 / 56.04 | element 1, asphere |
| 3 | 99.6579 | 0.088 | air | asphere |
| 4 | -14.6765 | 0.2 | 1.63551 / 23.9 | element 2, asphere |
| 5 | 3.01732 | 0.252 | air | asphere |
| 6 | -6.31497 | 0.597 | 1.63551 / 23.9 | element 3, asphere |
| 7 | -6.65299 | 0.411 | air | asphere |
| 8 | -1.81343 | 0.3 | 1.5434 / 56.04 | element 4, asphere |
| 9 | -1.31209 | 0.681 | air | asphere |
| 10 | -44.87922 | 0.2 | 1.5434 / 56.04 | element 5, asphere |
| 11 | 2.04691 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.0731906 | 3.0454133E-01 | -1.5990384E-01 | 1.7247286E-01 | -5.3178441E-02 | -2.276605E-02 | 4.8223278E-02 |
| 3 | -10.1399077 | 4.0884605E-02 | 7.1663951E-02 | -1.653985E-01 | 2.8153214E-01 | -3.5115313E-01 | 1.9300135E-01 |
| 4 | -8.7325444 | 1.0926734E-01 | 4.19971E-02 | 2.0010795E-01 | -7.299783E-01 | 8.3838365E-01 | -2.8308539E-01 |
| 5 | 6.397262 | 5.0503278E-02 | 2.0519314E-01 | 3.4434102E-02 | -2.93792E-01 | 4.0531854E-01 | 8.3857848E-01 |
| 6 | -3.7252706 | -1.8102233E-01 | -3.0449414E-02 | 2.8735459E-01 | -4.7439132E-01 | 1.4101685E-01 | 0 |
| 7 | -10.4797096 | -1.015968E-01 | -3.8584449E-02 | 1.3304889E-01 | -5.5892757E-02 | 1.592869E-02 | 0 |
| 8 | -0.41972599 | 3.26494E-02 | 3.5012275E-02 | -1.6276124E-01 | 2.0346862E-01 | -9.7182313E-02 | 1.7144587E-02 |
| 9 | -2.9393751 | 5.8819137E-02 | 6.0098782E-02 | -7.6772582E-02 | 3.8460773E-02 | -9.4639185E-03 | 8.2664368E-04 |
| 10 | 7.2201964 | -6.9397631E-02 | 3.5778296E-02 | -1.0729204E-02 | 2.148433E-03 | -2.439266E-04 | 1.1524539E-05 |
| 11 | -10.9999986 | -8.4004663E-02 | 3.4511556E-02 | -1.0919218E-02 | 2.1061098E-03 | -2.1868938E-04 | 9.5754576E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.252 | mm | 0.017 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Table 2 of the patent prints the first row of the aspheric terms (KA, A4 to A10) with the surface
  number 1. Surface 1 is the flat stop and is not marked as aspheric, and Examples 2 and 3 have the
  row at surface 2, so the row is given here for surface 2.
- The patent prints KA = 1 + K. The table above holds K = KA - 1.
