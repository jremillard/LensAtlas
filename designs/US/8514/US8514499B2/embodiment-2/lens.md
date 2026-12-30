# Miniature camera lens, 6 elements, 5.38 mm, f/2.27

- lens: US8514499B2/embodiment-2
- source: US8514499B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.38
- f_number: 2.27
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.38 mm at f/2.27, with a
half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 2.3317 | 0.599 | 1.544 / 55.9 | element 1, asphere |
| 3 | -100 | 0.247 | air | asphere |
| 4 | infinity | -0.046 | air |  |
| 5 | 4.3635 | 0.257 | 1.64 / 23.3 | element 2, asphere |
| 6 | 2.13997 | 0.644 | air | asphere |
| 7 | 32.2321 | 0.551 | 1.544 / 55.9 | element 3, asphere |
| 8 | -13.2316 | 0.625 | air | asphere |
| 9 | -1.99029 | 0.31 | 1.64 / 23.3 | element 4, asphere |
| 10 | -2.90974 | 0.061 | air | asphere |
| 11 | -100 | 0.604 | 1.544 / 55.9 | element 5, asphere |
| 12 | -1.329 | 0.406 | air | asphere |
| 13 | -6.4139 | 0.353 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.8027 | 0.5 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 1.103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.587185 | -6.04665E-03 | 1.15411E-03 | -5.0262E-03 | 2.30444E-03 | 5.53011E-04 | -1.09054E-03 |
| 3 | -1 | -8.39945E-03 | 2.1898E-02 | -1.78245E-02 | 2.56449E-03 | 2.4326E-03 | -1.54819E-03 |
| 5 | -9.02493 | -7.57332E-02 | 9.01139E-02 | -4.87464E-02 | -6.5675E-05 | 9.51173E-03 | -2.50178E-03 |
| 6 | -2.67138 | -6.78386E-02 | 9.00391E-02 | -4.879E-02 | 6.72578E-03 | 5.00932E-03 | -1.52297E-03 |
| 7 | -1 | -5.63955E-02 | -4.61324E-03 | -3.71956E-03 | 2.27756E-03 | -1.15273E-03 | -1.99208E-04 |
| 8 | -1 | -4.65608E-02 | -1.14612E-02 | 9.8443E-04 | -1.50061E-03 | 1.50557E-03 | -5.10483E-04 |
| 9 | -0.654001 | 3.19951E-02 | -2.86763E-02 | 9.79246E-03 | 1.44813E-03 | -6.50917E-04 | 0 |
| 10 | 0.683621 | -4.33871E-02 | 3.32946E-02 | -1.70888E-02 | 5.69948E-03 | -6.16016E-04 | 0 |
| 11 | -8.3927 | -1.06806E-01 | 5.77943E-02 | -1.74618E-02 | 1.52686E-03 | 2.81114E-04 | -5.96364E-05 |
| 12 | -4.27775 | -3.82481E-02 | 1.3586E-02 | 5.72007E-03 | -3.5809E-03 | 6.59095E-04 | -4.44476E-05 |
| 13 | -84.8439 | -2.1843E-02 | 4.97113E-03 | -3.85486E-04 | 5.61579E-06 | 6.26694E-07 | -1.96345E-08 |
| 14 | -9.18727 | -3.22683E-02 | 6.47969E-03 | -1.03139E-03 | 9.63645E-05 | -4.85608E-06 | 1.06138E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.38 | mm | 0.0215 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
