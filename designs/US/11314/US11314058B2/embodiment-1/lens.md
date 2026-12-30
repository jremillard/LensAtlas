# Miniature camera lens, 6 elements, 3.553 mm, f/1.87

- lens: US11314058B2/embodiment-1
- source: US11314058B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.553
- f_number: 1.87
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−−++−refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.553 mm at f/1.87, with a half field of 39.3 degrees.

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
- Half field: 39.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.282 | air | stop in the patent, stop |
| 2 | 1.657 | 0.489 | 1.5457 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 1.631 | 0.069 | air | 2 in the patent, asphere |
| 4 | 1.56 | 0.232 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.467 | 0.136 | air | 4 in the patent, asphere |
| 6 | 3.634 | 0.407 | 1.5457 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 3.489 | 0.025 | air | 6 in the patent, asphere |
| 8 | 2.909 | 0.377 | 1.5456 / 56.03 | 7 in the patent, element 4, asphere |
| 9 | -63.72 | 0.456 | air | 8 in the patent, asphere |
| 10 | 3.078 | 0.524 | 1.5457 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -12.176 | 0.682 | air | 10 in the patent, asphere |
| 12 | 6.922 | 0.465 | 1.5456 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.659 | 0.351 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5183 / 64.17 | 13 in the patent |
| 15 | infinity | 0.312 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.65777 | -3.1163E-02 | 4.1778E-02 | -1.4869E-01 | 2.8627E-01 | -3.1025E-01 | 1.6729E-01 | -2.8314E-02 |
| 3 | -14.551 | -8.7066E-02 | 2.1805E-01 | -3.1194E-01 | 3.8168E-01 | -2.1679E-01 | -2.1329E-02 | 1.0234E-01 |
| 4 | -4.2516 | -4.2322E-01 | 5.2508E-01 | -2.7281E-01 | -5.5592E-03 | 6.4379E-02 | -1.345E-01 | 1.0846E-01 |
| 5 | -1.0158 | -2.0331E-01 | 3.1026E-01 | -4.5101E-01 | 1.256E+00 | -2.306E+00 | 2.0197E+00 | -6.7176E-01 |
| 6 | 10.189 | -3.0656E-02 | -3.2853E-02 | 1.2792E-01 | -8.1083E-01 | 1.5439E+00 | -1.2725E+00 | 4.5846E-01 |
| 7 | -63.061 | -3.4783E-01 | -1.2183E-01 | 1.4442E+00 | -2.6756E+00 | 2.3574E+00 | -1.0668E+00 | 2.6153E-01 |
| 8 | 2.7757 | -6.5736E-01 | 4.1641E-01 | 1.3001E-01 | 4.423E-01 | -1.7298E+00 | 1.6406E+00 | -5.0113E-01 |
| 9 | 2758 | -2.6196E-01 | 5.6274E-02 | 2.9689E-01 | -4.0048E-01 | 2.015E-01 | -4.5741E-02 | 4.284E-03 |
| 10 | -46.509 | -1.2017E-02 | -1.4904E-01 | -6.0029E-02 | 3.35E-01 | -3.1814E-01 | 1.3244E-01 | -2.0896E-02 |
| 11 | -64.766 | -7.3885E-02 | -1.4112E-02 | -8.6332E-02 | 1.4575E-01 | -7.5562E-02 | 1.6448E-02 | -1.1582E-03 |
| 12 | -2273.1 | -2.9786E-01 | 1.2857E-01 | 2.0098E-03 | -1.4703E-02 | 4.106E-03 | -4.2743E-04 | 1.1809E-05 |
| 13 | -15.501 | -1.585E-01 | 1.1763E-01 | -5.0428E-02 | 1.382E-02 | -2.3866E-03 | 2.3498E-04 | -9.965E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.553 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.305 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but all 4 materials are known glasses or
  plastics that have this index at 555 nm, and none fits the d line. For example, 1.5183 is the
  glass or plastic with 1.51680 at the d line. So the line named in the patent is probably wrong. It
  is kept here as printed.
