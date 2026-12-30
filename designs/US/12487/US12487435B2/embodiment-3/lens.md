# Miniature camera lens, 5 elements, 3.1 mm, f/2.46

- lens: US12487435B2/embodiment-3
- source: US12487435B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1
- f_number: 2.46
- half_field_deg: 42.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens assembly and photographing module". It has 5
elements and 10 aspheric surfaces. The focal length is 3.1 mm at f/2.46, with a half field of 42.99
degrees.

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
- Half field: 42.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.197 | air | stop |
| 2 | 0.886 | 0.378 | 1.545 / 56 | element 1, asphere |
| 3 | 2.574 | 0.055 | air | asphere |
| 4 | -41.434 | 0.201 | 1.681 / 18.2 | element 2, asphere |
| 5 | 14.595 | 0.26 | air | asphere |
| 6 | -3.938 | 0.208 | 1.671 / 19.2 | element 3, asphere |
| 7 | -7.888 | 0.274 | air | asphere |
| 8 | -2.167 | 0.514 | 1.566 / 37.4 | element 4, asphere |
| 9 | -1.042 | 0.418 | air | asphere |
| 10 | -1.88 | 0.33 | 1.545 / 56 | element 5, asphere |
| 11 | 3.273 | 0.333 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.7275 | 7.4506E-01 | -1.5399E+00 | 7.0623E+00 | -1.9317E+01 | 2.7233E+00 | 8.3768E+01 | 1.8347E+00 |
| 3 | -8.1135 | 5.1893E-02 | -3.2037E+00 | 3.5453E+01 | -2.3566E+02 | 7.2215E+02 | -2.3483E+02 | -4.8083E+03 |
| 4 | 90.001 | 1.2915E-02 | 1.1303E+00 | -5.3803E+00 | 1.3344E+01 | 2.7186E+01 | -1.6361E+02 | 1.2787E+01 |
| 5 | 35.161 | 3.3041E-01 | -5.4459E-01 | 1.6585E+01 | -1.0552E+02 | 3.3667E+02 | 4.6278E+02 | -6.8323E+03 |
| 6 | 37.018 | -3.1369E-01 | -1.6649E-01 | 2.4314E+00 | -1.693E+01 | 6.5287E+01 | -1.2491E+02 | -1.4732E+01 |
| 7 | 76.518 | -2.3934E-01 | 6.2109E-02 | -9.0392E-01 | 7.1862E+00 | -2.7194E+01 | 6.4126E+01 | -8.5359E+01 |
| 8 | 1.7178 | -1.0098E-01 | -3.9912E-02 | 3.7193E-01 | -1.9136E+00 | 3.617E+00 | -1.8564E+00 | -1.2075E+00 |
| 9 | -0.40734 | 1.4367E-01 | -2.2287E-03 | -8.2186E-02 | 2.3278E-01 | -1.7033E-01 | 5.5211E-02 | -3.2427E-02 |
| 10 | -0.29668 | -2.201E-03 | 3.732E-02 | 7.8394E-03 | -1.308E-02 | 4.3813E-03 | -5.9274E-04 | 1.8982E-05 |
| 11 | -23.663 | -1.3614E-01 | 9.0109E-02 | -4.6887E-02 | 1.5196E-02 | -3.039E-03 | 3.783E-04 | -2.967E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -6.3222E+02 | 7.7417E+02 |
| 3 | 1.2522E+04 | -1.0022E+04 |
| 4 | 8.856E+02 | -9.9688E+02 |
| 5 | 1.883E+04 | -1.6511E+04 |
| 6 | 6.231E+02 | -1.0313E+03 |
| 7 | 5.6206E+01 | -1.3834E+01 |
| 8 | 1.5072E+00 | -4.0709E-01 |
| 9 | 1.9087E-02 | -2.7883E-03 |
| 10 | 2.2219E-06 | -7.25E-08 |
| 11 | 1.3265E-06 | -6.9E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
