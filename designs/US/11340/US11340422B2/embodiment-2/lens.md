# Miniature camera lens, 6 elements, 3.245 mm, f/2

- lens: US11340422B2/embodiment-2
- source: US11340422B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.236
- f_number: 2
- half_field_deg: 45.065
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.236 mm at f/2, with a half field of
45.065 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.472 | 0.22 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 3.061 | 0.035 | air | asphere |
| 3 | 2.455 | 0.446 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 11.123 | 0.17 | air | asphere |
| 5 | 3.021 | 0.23 | 1.6613 / 20.37 | element 3, asphere |
| 6 | 3.034 | 0.316 | air | asphere |
| 7 | -4.335 | 0.412 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -1.973 | 0.189 | air | asphere |
| 9 | -0.762 | 0.289 | 1.6713 / 19.24 | element 5, asphere |
| 10 | -1.204 | 0.039 | air | asphere |
| 11 | 1.022 | 0.875 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.095 | 0.968 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.51915 | -7.0642E-02 | 4.8663E-02 | -1.2335E-01 | 2.3327E-02 | 5.4276E-02 | 1.4396E-02 | -3.7048E-02 |
| 2 | 3.0237 | 1.0628E-02 | 3.9249E-02 | -2.6565E-01 | -6.3143E-02 | 3.0421E-01 | 2.237E-01 | -4.3988E-01 |
| 3 | 1.3888 | 7.2912E-02 | 1.4007E-02 | -2.1033E-01 | -8.6816E-02 | 1.7497E-01 | 2.2774E-01 | -4.546E-01 |
| 4 | 0 | -1.0466E-01 | 4.0057E-02 | -1.7123E-01 | 1.4575E-02 | 8.0024E-02 | -1.0898E-01 | 3.202E-02 |
| 5 | -4.1978 | -1.1134E-01 | -5.4447E-02 | -9.4642E-02 | 1.7228E-04 | 9.6795E-02 | 1.2413E-01 | -7.4532E-02 |
| 6 | 3.6542 | -4.2462E-02 | -9.758E-02 | -8.2571E-03 | 5.9037E-02 | -4.8256E-03 | -1.5793E-02 | 1.3241E-02 |
| 7 | 0 | -1.2254E-01 | 3.6266E-02 | 2.6823E-02 | -2.4116E-02 | -7.6451E-03 | 7.7772E-02 | -6.4796E-02 |
| 8 | 1.4458 | -1.3131E-01 | 4.9491E-02 | 2.8107E-02 | 1.108E-02 | 1.1826E-02 | 5.6993E-03 | -2.55E-04 |
| 9 | -6.0415 | -2.6048E-02 | -4.2334E-03 | 6.0909E-03 | 5.5772E-04 | -3.7642E-03 | -1.9892E-03 | -5.3571E-04 |
| 10 | -5.2525 | 4.0497E-02 | -1.7731E-02 | -1.1113E-03 | 3.5478E-04 | 2.0451E-04 | 6.3284E-05 | -2.8582E-05 |
| 11 | -7.2889 | -7.3943E-02 | 1.1103E-02 | 1.2916E-04 | -4.4571E-05 | -5.2037E-06 | -2.0574E-06 | 3.2087E-07 |
| 12 | -4.5864 | -3.9496E-02 | 6.8057E-03 | -9.5068E-04 | 5.3479E-05 | -4.5437E-07 | -7.4363E-08 | 6.2952E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.236 | mm | 0.0135 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
