# Miniature camera lens, 4 elements, 4.88 mm, f/2.69

- lens: US7889441B2/lens-table-2
- source: US7889441B2
- example: Lens table 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 2.69
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Techwin Co., Ltd. from the patent "Lens system". It has 4
elements and 7 aspheric surfaces. The focal length is 4.88 mm at f/2.69, with a half field of 36.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.08255 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4768 | 1.4238 | 1.62263 / 58.2 | element 1, asphere |
| 2 | -2.2394 | 0.1651 | air | asphere |
| 3 | -10.7704 | 0.7438 | 1.68893 / 31.2 | element 2 |
| 4 | 2.6433 | 0.4632 | air | asphere |
| 5 | -126.6162 | 1.55 | 1.5312 / 56.5 | element 3, asphere |
| 6 | -1.7743 | 0.3093 | air | asphere |
| 7 | 5.5604 | 0.6732 | 1.54353 / 56.2 | element 4, asphere |
| 8 | 1.3556 | 0.362 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.8668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5.971 | -1.4841E-02 | -7.73701E-03 | -1.59032E-03 | -8.15203E-04 | 0 |
| 2 | -5.7631 | -3.66858E-02 | 2.97241E-03 | -3.14422E-03 | 0 | 0 |
| 4 | -3.2455 | -1.1486E-02 | 1.17678E-02 | -3.40949E-03 | 4.01634E-04 | 0 |
| 5 | 4934.8764 | 1.39968E-02 | -1.22754E-02 | 6.52061E-03 | -1.03797E-03 | 0 |
| 6 | -6.1595 | -6.50095E-02 | 3.6239E-02 | -1.5828E-02 | 4.11881E-03 | -3.80797E-04 |
| 7 | -48.6424 | -6.99085E-02 | 6.80381E-03 | 7.85539E-04 | -9.70458E-05 | 0 |
| 8 | -4.5152 | -4.27646E-02 | 7.36195E-03 | -1.04778E-03 | 8.2365E-05 | -2.623E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
