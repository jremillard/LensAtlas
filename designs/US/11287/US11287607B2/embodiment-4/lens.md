# Camera lens, 5 elements, 16.478 mm, f/2.5

- lens: US11287607B2/embodiment-4
- source: US11287607B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.478
- f_number: 2.5
- half_field_deg: 8.995
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera lens". It has 5 elements and
10 aspheric surfaces. The focal length is 16.478 mm at f/2.5, with a half field of 8.995 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.179 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9634 | 4.6 | 1.5439 / 55.95 | element 1, asphere |
| 2 | -35.2721 | 1.487 | air | asphere |
| 3 | -3.0679 | 0.557 | 1.6606 / 20.4 | element 2, asphere |
| 4 | -27.89 | 0.53 | air | asphere |
| 5 | 9.1298 | 0.755 | 1.6608 / 20.4 | element 3, asphere |
| 6 | -44.2634 | 0.549 | air | asphere |
| 7 | -4.3992 | 0.399 | 1.615 / 25.92 | element 4, asphere |
| 8 | -4.2435 | 0.05 | air | asphere |
| 9 | 5.6357 | 1.929 | 1.5439 / 55.95 | element 5, asphere |
| 10 | 5.8279 | 0.5 | air | asphere |
| 11 | infinity | 6 | 1.7725 / 49.6 |  |
| 12 | infinity | 1.964 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.9317E-05 | 3.1747E-06 | -4.296E-07 | 0 | 0 | 0 |
| 2 | 0 | 9.2222E-04 | -1.1761E-04 | 3.1744E-06 | 0 | 0 | 0 |
| 3 | -10.859 | 2.3729E-03 | -3.8598E-03 | 1.0791E-03 | -1.2446E-04 | 4.7457E-06 | 0 |
| 4 | 0 | 4.6614E-02 | -2.4695E-02 | 7.1474E-03 | -1.3064E-03 | 1.5999E-04 | -1.0112E-05 |
| 5 | 0 | 1.3555E-02 | -5.0604E-03 | -1.2912E-03 | 6.2364E-04 | -3.4468E-05 | -3.232E-06 |
| 6 | 0 | -2.7598E-03 | 8.2922E-03 | -8.6939E-03 | 3.1651E-03 | -5.063E-04 | 3.2676E-05 |
| 7 | 0 | -9.8487E-04 | 1.3209E-02 | -1.2364E-02 | 5.2167E-03 | -1.0819E-03 | 8.7987E-05 |
| 8 | -1.9155 | 1.6941E-02 | -1.117E-02 | 5.0192E-03 | -1.0912E-03 | 7.1087E-05 | 3.5048E-06 |
| 9 | 5.3947 | 5.8242E-03 | -1.8439E-02 | 1.1069E-02 | -3.6454E-03 | 6.1469E-04 | -4.2859E-05 |
| 10 | 5.8437 | -8.8864E-03 | -1.8093E-03 | 1.4711E-03 | -6.4484E-04 | 1.341E-04 | -1.2036E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.478 | mm | 0.0659 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 9.762 | mm | 0.0781 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.266 | mm | 0.0421 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 11.523 | mm | 0.0922 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 98.677 | mm | 0.789 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | 69.275 | mm | 0.554 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
