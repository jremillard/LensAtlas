# Miniature camera lens, 3 elements, 1.976 mm, f/2.2

- lens: US9274310B1/embodiment-6
- source: US9274310B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.976
- f_number: 2.2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens". It has 3
elements and 6 aspheric surfaces. The focal length is 1.976 mm at f/2.2, with a half field of 41.5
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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.13 | 0.3 | 1.544 / 55.9 | element 1, stop, asphere |
| 2 | 3.22 | 0.4 | air | asphere |
| 3 | -1.56 | 0.83 | 1.544 / 55.9 | element 2, asphere |
| 4 | -0.56 | 0.03 | air | asphere |
| 5 | 1.01 | 0.26 | 1.642 / 22 | element 3, asphere |
| 6 | 0.46 | 0.35 | air | asphere |
| 7 | infinity | 0.61 | 1.517 / 64.2 |  |
| 8 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.905 | 9.957E-01 | -2.2983E+00 | 6.0966E+00 | -6.5364E+00 | 1.8006E+00 | 2.8817E-02 | 0 |
| 2 | 15.108 | 7.7477E-02 | -4.3942E-02 | 2.2304E+00 | -6.8565E+00 | 1.5178E+01 | -6.346E+00 | 0 |
| 3 | -0.82784 | -1.7217E-01 | -1.6004E+00 | 2.0503E+00 | -9.6883E-01 | 4.2265E+00 | -1.3111E+00 | 0 |
| 4 | -0.79302 | 8.3617E-01 | -1.5997E+00 | 1.3744E+00 | 4.8172E-01 | -2.3158E+00 | 1.9534E+00 | 0 |
| 5 | -21.839 | -1.6896E-01 | -2.0626E-01 | 4.0391E-01 | -2.011E-01 | 2.0472E-02 | -2.1246E-04 | 0 |
| 6 | -4.7611 | -2.5752E-01 | 2.0412E-01 | -1.3181E-01 | 6.9668E-02 | -2.2831E-02 | 2.659E-03 | 3.3931E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.976 | mm | 0.0079 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.24 | mm | 0.00992 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -1.61411): radii printed to two decimals (1.01/0.46)
  give -1.614 against the printed -1.59.
