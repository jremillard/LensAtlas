# Miniature camera lens, 5 elements, 3.075 mm, f/2.08

- lens: US11803037B2/embodiment-1
- source: US11803037B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.075
- f_number: 2.08
- half_field_deg: 47.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.075 mm at f/2.08, with a half
field of 47.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.186 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.538 | 0.45 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 3.211 | 0.298 | air | asphere |
| 3 | 9.322 | 0.22 | 1.6613 / 20.37 | element 2, asphere |
| 4 | 4.587 | 0.102 | air | asphere |
| 5 | -10.152 | 0.5 | 1.6074 / 56.65 | element 3, asphere |
| 6 | -2.594 | 0.614 | air | asphere |
| 7 | 3.846 | 0.362 | 1.6359 / 23.82 | element 4, asphere |
| 8 | 5.33 | 0.177 | air | asphere |
| 9 | 1.087 | 0.426 | 1.6153 / 25.94 | element 5, asphere |
| 10 | 0.759 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.9242 | -1.0939E-01 | 9.8433E-01 | -1.0117E+01 | 5.9216E+01 | -2.1778E+02 | 5.0376E+02 | -7.1347E+02 |
| 2 | 11.448 | -4.8863E-02 | 1.0701E-01 | -2.1354E+00 | 1.453E+01 | -6.0004E+01 | 1.4982E+02 | -2.242E+02 |
| 3 | -27.66 | -1.8952E-01 | 2.1983E-01 | -2.1485E+00 | 7.13E+00 | -1.5203E+01 | 1.8583E+01 | -1.1478E+01 |
| 4 | 6.9662 | -1.5141E-01 | 1.7823E-01 | -5.6823E-01 | 7.9169E-01 | -3.4547E-01 | -8.0908E-01 | 1.887E+00 |
| 5 | 35.335 | -7.8799E-02 | -7.543E-02 | 7.14E-01 | -1.4206E+00 | 5.5813E-01 | 2.8179E+00 | -5.1729E+00 |
| 6 | 0.67409 | -9.2378E-02 | -2.1947E-01 | 9.3621E-01 | -2.6883E+00 | 5.4613E+00 | -7.2643E+00 | 5.9576E+00 |
| 7 | 3.457 | 2.0213E-01 | -3.9623E-01 | 3.9965E-01 | -3.5399E-01 | 2.2201E-01 | -8.9243E-02 | 2.0281E-02 |
| 8 | 3.4601 | 1.0253E-01 | 1.6169E-02 | -2.5522E-01 | 2.8495E-01 | -1.6968E-01 | 6.0623E-02 | -1.2792E-02 |
| 9 | -1.4665 | -6.449E-01 | 5.2496E-01 | -3.117E-01 | 1.2962E-01 | -3.5453E-02 | 6.2128E-03 | -6.7239E-04 |
| 10 | -3.3391 | -2.9792E-01 | 2.541E-01 | -1.6016E-01 | 6.9277E-02 | -1.9454E-02 | 3.4341E-03 | -3.6593E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 5.6501E+02 | -1.92E+02 |
| 2 | 1.8432E+02 | -6.4193E+01 |
| 3 | 7.4089E-01 | 2.4559E+00 |
| 4 | -1.7156E+00 | 6.1859E-01 |
| 5 | 3.5568E+00 | -9.0031E-01 |
| 6 | -2.6653E+00 | 4.9135E-01 |
| 7 | -1.996E-03 | 1.9194E-05 |
| 8 | 1.463E-03 | -6.983E-05 |
| 9 | 4.1005E-05 | -1.0798E-06 |
| 10 | 2.1479E-05 | -5.3337E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.075 | mm | 0.0149 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The focal length 3.088 mm of the first reading belongs to another embodiment. The table of values
  prints 3.075 mm for embodiment 1; the lens table gives 3.088 mm.
