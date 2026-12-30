# Camera lens, 5 elements, 16.533 mm, f/2.5

- lens: US11378775B2/embodiment-3
- source: US11378775B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.533
- f_number: 2.5
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera lens". It has 5 elements and
10 aspheric surfaces. The focal length is 16.533 mm at f/2.5, with a half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.137 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9599 | 4.553 | 1.5439 / 55.95 | element 1, asphere |
| 2 | -48.664 | 1.535 | air | asphere |
| 3 | -3.533 | 0.276 | 1.6606 / 20.4 | element 2, asphere |
| 4 | -18.8333 | 0.272 | air | asphere |
| 5 | 18.5184 | 1.198 | 1.6606 / 20.4 | element 3, asphere |
| 6 | -55.0356 | 0.493 | air | asphere |
| 7 | -4.5524 | 1.076 | 1.615 / 25.92 | element 4, asphere |
| 8 | -4.2366 | 0.081 | air | asphere |
| 9 | 5.7382 | 2.068 | 1.5439 / 55.95 | element 5, asphere |
| 10 | 5.8046 | 0.5 | air | asphere |
| 11 | infinity | 6 | 1.7725 / 49.6 |  |
| 12 | infinity | 1.841 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.3007E-05 | 7.0614E-06 | -4.7619E-07 | 0 | 0 | 0 |
| 2 | 0 | -6.4283E-05 | 5.6494E-05 | -8.2921E-06 | 0 | 0 | 0 |
| 3 | -10.862 | 7.168E-03 | -8.9927E-03 | 3.1817E-03 | -5.0425E-04 | 2.891E-05 | 0 |
| 4 | 0 | 4.4715E-02 | -2.1906E-02 | 4.3028E-03 | -8.1889E-05 | -6.1647E-05 | 3.8884E-06 |
| 5 | 0 | 1.2997E-02 | -2.6397E-03 | -3.1795E-03 | 1.439E-03 | -1.8965E-04 | 6.2731E-06 |
| 6 | 0 | -5.0769E-03 | 7.569E-03 | -7.3717E-03 | 2.7639E-03 | -4.6618E-04 | 3.1374E-05 |
| 7 | 0 | 2.808E-03 | 6.954E-03 | -8.173E-03 | 3.742E-03 | -8.0178E-04 | 6.6348E-05 |
| 8 | -1.7135 | 1.6467E-02 | -1.1647E-02 | 5.183E-03 | -1.1326E-03 | 9.9078E-05 | -1.3234E-06 |
| 9 | 5.1028 | 4.7754E-03 | -1.5056E-02 | 8.0189E-03 | -2.3495E-03 | 3.463E-04 | -2.103E-05 |
| 10 | 5.3531 | -1.1425E-02 | -5.7153E-04 | 6.7E-04 | -3.2326E-04 | 6.4624E-05 | -5.6272E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.533 | mm | 0.0661 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 10.057 | mm | 0.0805 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.631 | mm | 0.053 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 21.114 | mm | 0.169 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 43.223 | mm | 0.346 | printed | lens table of Embodiment 3 in text.md |
| f_element5 | focal length of element 5 in air |  | 77.039 | mm | 0.616 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
