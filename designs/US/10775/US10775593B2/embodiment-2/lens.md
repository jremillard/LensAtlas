# Miniature camera lens, 5 elements, 3.543 mm, f/1.7

- lens: US10775593B2/embodiment-2
- source: US10775593B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.543
- f_number: 1.7
- half_field_deg: 41.925
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.543 mm at
f/1.7, with a half field of 41.92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.404 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.925 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.393 | 0.591 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 5.278 | 0.088 | air | asphere |
| 3 | 56.216 | 0.145 | 1.847 / 23.8 | element 2, asphere |
| 4 | 7.694 | 0.439 | air | asphere |
| 5 | -8.502 | 0.162 | 2.024 / 20.41 | element 3, asphere |
| 6 | -10.006 | 0.27 | air | asphere |
| 7 | -5.209 | 0.927 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.055 | 0.409 | air | asphere |
| 9 | -3.414 | 0.368 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.694 | 0.344 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.028418 | -9.3075E-03 | 7.0391E-02 | -2.0044E-01 | 3.4988E-01 | -3.8485E-01 | 2.5512E-01 | -8.5426E-02 |
| 2 | -49.446 | -5.9279E-05 | -1.5598E-01 | 6.53E-01 | -1.3708E+00 | 1.648E+00 | -1.0832E+00 | 2.9039E-01 |
| 3 | 99.288 | 4.5512E-03 | 1.1752E-01 | -2.7005E-02 | -6.1132E-02 | 7.6061E-02 | -1.1166E-02 | -1.1757E-02 |
| 4 | 51.117 | 6.9188E-03 | 6.6168E-01 | -3.1897E+00 | 9.8187E+00 | -1.7039E+01 | 1.5564E+01 | -5.8299E+00 |
| 5 | 89.709 | -1.9973E-01 | 3.2728E-01 | -1.7652E+00 | 5.5267E+00 | -1.0149E+01 | 9.8172E+00 | -3.778E+00 |
| 6 | 60.515 | -1.4956E-01 | -1.6739E-02 | 1.5041E-01 | -3.8833E-01 | 4.4047E-01 | -1.7819E-01 | 1.6049E-02 |
| 7 | 6.0609 | -7.6356E-02 | 7.1409E-02 | -7.4962E-02 | 6.0451E-02 | -2.3894E-02 | 4.3797E-03 | -2.8406E-04 |
| 8 | -0.84424 | 1.4337E-01 | -1.3785E-01 | 1.0556E-01 | -4.3144E-02 | 1.0729E-02 | -1.5337E-03 | 8.658E-05 |
| 9 | -10.419 | -7.5177E-02 | 2.7208E-02 | -3.2658E-03 | 2.4382E-04 | -5.5456E-05 | 9.4071E-06 | -5.2606E-07 |
| 10 | -10.917 | -5.937E-02 | 2.3386E-02 | -7.9779E-03 | 1.7609E-03 | -2.4028E-04 | 1.8795E-05 | -6.332E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.543 | mm | 0.0142 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -10.46 | mm | 0.0837 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -57.919 | mm | 0.463 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -2.057 | mm | 0.0165 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -58.4211). The patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Aperture: the F-number is calculated from the printed entrance pupil diameter of 2.08 mm. Field:
  the text gives a full field of 83.85 degrees.
