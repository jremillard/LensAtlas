# Miniature camera lens, 6 elements, 4.856 mm, f/1.7

- lens: US11442246B2/embodiment-1
- source: US11442246B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 1.7
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.84 mm at f/1.7, with a half field of
39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.607 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.896 | 0.921 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 4.36 | 0.113 | air | asphere |
| 3 | 4.212 | 0.246 | 1.67 / 19.39 | element 2, asphere |
| 4 | 3.562 | 0.461 | air | asphere |
| 5 | -18.41 | 0.3 | 1.5444 / 55.82 | element 3, asphere |
| 6 | 10.104 | 0.071 | air | asphere |
| 7 | 2.817 | 0.434 | 1.6153 / 25.94 | element 4, asphere |
| 8 | 3.618 | 0.443 | air | asphere |
| 9 | 32.244 | 0.626 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -2.255 | 0.658 | air | asphere |
| 11 | -5.743 | 0.435 | 1.5438 / 56.03 | element 6, asphere |
| 12 | 2.548 | 0.34 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2677 | 1.6924E-03 | 1.1989E-02 | -1.3615E-02 | 8.5973E-03 | -2.1572E-03 | 0 | 0 |
| 2 | -6.1391 | -5.109E-02 | 2.1473E-02 | -2.7861E-02 | 3.2634E-02 | -1.7473E-02 | 3.3567E-03 | 0 |
| 3 | 4.9364 | -8.5973E-02 | -3.7033E-02 | 1.2124E-01 | -1.0376E-01 | 5.3518E-02 | -1.7492E-02 | 2.9762E-03 |
| 4 | 5.2025 | -4.1706E-02 | -3.9884E-02 | 1.7463E-01 | -2.7411E-01 | 2.8045E-01 | -1.6038E-01 | 3.8875E-02 |
| 5 | 2.6132 | 6.7816E-03 | -1.8419E-02 | 2.3839E-02 | -1.3795E-01 | 1.9881E-01 | -1.2655E-01 | 3.0636E-02 |
| 6 | 2.0044 | -2.7625E-01 | 5.8363E-01 | -7.8562E-01 | 6.0787E-01 | -2.7854E-01 | 6.6252E-02 | -5.3943E-03 |
| 7 | -28.103 | -2.3123E-01 | 3.6331E-01 | -4.0121E-01 | 2.7828E-01 | -1.2801E-01 | 3.5437E-02 | -4.256E-03 |
| 8 | -13.208 | -1.2608E-01 | 8.2317E-02 | -3.9002E-02 | 6.6961E-03 | 8.4797E-04 | -3.1055E-04 | 1.334E-05 |
| 9 | -57.397 | -1.2046E-02 | -3.5256E-02 | 2.9768E-02 | -1.3203E-02 | 2.7647E-03 | -2.101E-04 | 0 |
| 10 | -0.90375 | 2.8407E-02 | -2.9825E-02 | 1.527E-02 | -2.8968E-03 | 1.4097E-04 | 1.7309E-05 | -1.5981E-06 |
| 11 | 1.3837 | -1.246E-01 | 5.1093E-02 | -1.0914E-02 | 1.642E-03 | -1.7217E-04 | 1.0815E-05 | -2.9572E-07 |
| 12 | -13 | -6.8355E-02 | 2.4081E-02 | -5.7589E-03 | 8.5942E-04 | -7.9044E-05 | 4.0343E-06 | -8.5201E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0403 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 4.872 mm, 0.7 % above the printed 4.84 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
