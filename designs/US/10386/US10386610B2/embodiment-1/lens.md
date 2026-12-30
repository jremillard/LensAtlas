# Miniature camera lens, 6 elements, 4.187 mm, f/2.2

- lens: US10386610B2/embodiment-1
- source: US10386610B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.187
- f_number: 2.2
- half_field_deg: 42.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.187 mm at f/2.2, with a half field of
42.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.83 | 0.447 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.449 | 0.095 | air | asphere |
| 3 | 6.028 | 0.421 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.139 | 0.314 | air | asphere |
| 5 | 10.382 | 0.6 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -5.099 | 0.268 | air | asphere |
| 7 | -4.845 | 0.315 | 1.7174 / 29.52 | element 4, asphere |
| 8 | -11.274 | 0.302 | air | asphere |
| 9 | 2.765 | 0.549 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -30.455 | 0.848 | air | asphere |
| 11 | -1.309 | 0.248 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -16.064 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.129 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.43167 | 3.768E-03 | -1.2576E-02 | -1.8108E-02 | 9.0779E-03 | 7.6676E-04 | 9.2605E-03 | -1.9775E-02 |
| 2 | -3.5511 | -1.453E-01 | 9.2446E-02 | -2.4078E-02 | -2.265E-02 | 1.0235E-02 | -1.9402E-03 | -9.6836E-03 |
| 3 | 10.246 | -1.7063E-01 | 1.7401E-01 | -5.8986E-02 | -1.945E-02 | 1.4556E-02 | 1.2389E-02 | -1.4409E-02 |
| 4 | 4.6291 | -5.5168E-02 | 7.5313E-02 | -2.6728E-02 | 1.8386E-02 | -3.04E-02 | 4.359E-02 | -2.6197E-02 |
| 5 | 0 | -5.6591E-02 | 1.2341E-03 | -1.4928E-02 | -1.8137E-02 | 2.8939E-02 | -2.3282E-02 | 1.1554E-02 |
| 6 | -2.9304 | -6.5469E-02 | -2.2515E-02 | 2.0478E-03 | 2.44E-03 | -1.3988E-02 | 8.8783E-03 | -1.5171E-03 |
| 7 | -47.703 | -1.2326E-01 | 7.1317E-02 | -1.3886E-02 | -1.1006E-04 | 2.5082E-03 | -1.2728E-03 | 1.6136E-04 |
| 8 | 1.6336 | -1.2265E-01 | 6.0312E-02 | -9.7547E-04 | -2.1256E-03 | -3.3075E-04 | 1.1049E-04 | -3.8642E-07 |
| 9 | -4.1431 | -6.2067E-02 | 2.5019E-03 | -7.437E-04 | -1.1372E-03 | 5.7258E-04 | -1.8646E-04 | 2.4761E-05 |
| 10 | 0 | 3.9644E-02 | -3.2272E-02 | 8.9758E-03 | -1.5501E-03 | 1.7882E-04 | -1.563E-05 | 9.1289E-07 |
| 11 | -1.6454 | 2.2748E-02 | -1.5547E-02 | 5.8386E-03 | -9.8725E-04 | 8.9942E-05 | -4.2333E-06 | 6.9825E-08 |
| 12 | -384.1 | 6.7307E-03 | -8.2422E-03 | 2.6576E-03 | -5.1127E-04 | 5.2708E-05 | -2.6678E-06 | 5.7305E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.187 | mm | 0.0167 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 42.66 deg | 3.928 | mm | 0.118 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
