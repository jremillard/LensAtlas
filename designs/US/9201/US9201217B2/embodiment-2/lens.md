# Miniature camera lens, 5 elements, 3.93 mm, f/2.4

- lens: US9201217B2/embodiment-2
- source: US9201217B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.4
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.93 mm at f/2.4, with a half field
of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop |
| 2 | 1.4343 | 0.67 | 1.535 / 55.7 | element 1, asphere |
| 3 | 29.3526 | 0.071 | air | asphere |
| 4 | -176.6591 | 0.28 | 1.633 / 23.6 | element 2, asphere |
| 5 | 2.874 | 0.29 | air | asphere |
| 6 | 11.3285 | 0.69 | 1.546 / 55.9 | element 3, asphere |
| 7 | -31.5121 | 0.35 | air | asphere |
| 8 | -3.8123 | 0.63 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.9759 | 0.47 | air | asphere |
| 10 | -0.7644 | 0.42 | 1.535 / 55.7 | element 5, asphere |
| 11 | -3.7445 | 0.06 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64 |  |
| 13 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2781 | 9.3864E-03 | 4.5911E-02 | -1.0249E-01 | 1.2582E-01 | -3.7221E-02 | -3.9071E-02 | 0 |
| 3 | -90 | -1.3223E-01 | 3.5435E-01 | -4.7456E-01 | 4.0675E-01 | -6.1274E-01 | 3.6571E-01 | 0 |
| 4 | 90 | -1.9177E-01 | 6.1262E-01 | -6.969E-01 | 1.7332E-01 | -6.778E-02 | 1.2566E-01 | 0 |
| 5 | -36.9939 | 7.6366E-02 | 2.0456E-01 | -2.79E-01 | 4.0583E-01 | -5.6925E-01 | 3.9783E-01 | 0 |
| 6 | 90 | -1.8603E-01 | -5.0914E-02 | 5.6585E-01 | -1.6984E+00 | 2.1361E+00 | -1.1369E+00 | 0 |
| 7 | 90 | -2.3007E-01 | 9.7175E-02 | -1.2593E-01 | -5.349E-02 | 1.2105E-01 | -5.2614E-02 | 0 |
| 8 | 6.4514 | -3.2838E-01 | 1.762E-02 | 1.8668E-01 | -2.5315E-01 | -1.3555E-01 | 3.7465E-01 | -1.509472E-01 |
| 9 | -0.7895 | -6.0208E-03 | 7.0032E-02 | -6.3554E-02 | 2.6913E-02 | 2.8565E-03 | -3.4819E-04 | -1.35118E-03 |
| 10 | -2.4312 | 2.4179E-01 | -1.1302E-01 | -9.1803E-02 | 9.6426E-02 | -5.4315E-03 | -2.7605E-02 | 1.2647E-02 |
| 11 | -62.7242 | 1.8092E-01 | -1.5412E-01 | 5.5985E-02 | -9.1657E-03 | -2.9531E-05 | 1.7189E-04 | -8.3176E-06 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -1.7381E-03 |
| 11 | -8.77E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.7827 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.4094 | mm | 0.0353 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.2967 | mm | 0.122 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.2646 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.8728 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.4649): printed fe2 does not follow from the printed
  radii and index 1.633 (table gives -4.465; an index near 1.641 would fit).
- **Doubtful value** `f_element5` (calculated -1.88801): printed fe5 does not follow from the
  printed radii, thickness and index (table gives -1.888).
