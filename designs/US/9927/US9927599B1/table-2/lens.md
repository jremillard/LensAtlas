# Miniature camera lens, 5 elements, 2.646 mm, f/2.205

- lens: US9927599B1/table-2
- source: US9927599B1
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.646
- f_number: 2.205
- half_field_deg: 40.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Optical camera lens". It has
5 elements and 10 aspheric surfaces. The focal length is 2.646 mm at f/2.21, with a half field of
40.36 degrees.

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
- Half field: 40.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.187 | air | stop in the patent, stop |
| 2 | 0.936 | 0.431 | 1.5441 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 5.242 | 0.036 | air | 2 in the patent, asphere |
| 4 | -14.236 | 0.221 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 4.21 | 0.188 | air | 4 in the patent, asphere |
| 6 | -26.855 | 0.13 | 1.689 / 31.3 | 5 in the patent, element 3, asphere |
| 7 | 322.422 | 0.3 | air | 6 in the patent, asphere |
| 8 | -3.152 | 0.494 | 1.5441 / 56.04 | 7 in the patent, element 4, asphere |
| 9 | -0.736 | 0.222 | air | 8 in the patent, asphere |
| 10 | -2.646 | 0.277 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 1.056 | 0.237 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.36 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.68059 | 9.595E-02 | 6.4028E-02 | 1.7086E-01 | -1.1471E+00 | -1.8365E-01 | 5.9434E+00 | -1.8072E+01 |
| 3 | 56.396 | -4.8484E-01 | 1.3323E+00 | -2.0936E+00 | -1.0831E+00 | -2.0872E+00 | -8.9164E-01 | 1.0491E+01 |
| 4 | 263.9 | -1.357E-01 | 1.8681E+00 | -3.1829E+00 | 1.9779E+00 | 2.7895E+00 | -2.4271E+01 | 5.1592E+01 |
| 5 | 34.109 | 1.7511E-01 | 1.4017E+00 | -2.8223E+00 | 1.4573E-01 | 1.3082E+01 | 6.0896E+01 | -1.3805E+02 |
| 6 | 2238.1 | -7.1828E-01 | -2.3256E-01 | 1.9141E+00 | -1.7496E+01 | 1.5663E+01 | 1.7885E+02 | -3.4663E+02 |
| 7 | -99.019 | -5.5878E-01 | -9.1569E-02 | 3.3349E-01 | -2.1007E+00 | -2.5588E+00 | 3.3545E+01 | -4.2223E+01 |
| 8 | 2.82 | 7.0137E-05 | -5.0375E-02 | 3.2835E-01 | -1.1161E+00 | 1.3392E+00 | -3.2181E-01 | -2.0929E-01 |
| 9 | -3.4433 | -1.6516E-01 | 1.3503E-01 | 2.5541E-01 | -3.5905E-01 | 1.2029E-01 | 4.3023E-02 | -2.9519E-02 |
| 10 | -26.142 | -3.4328E-01 | 2.8658E-01 | -1.064E-01 | 1.8947E-02 | -1.17E-04 | -3.5026E-04 | 2.3196E-06 |
| 11 | -10.491 | -2.1685E-01 | 1.5681E-01 | -8.5094E-02 | 2.3746E-02 | -1.5011E-03 | -8.8708E-04 | 1.6581E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.646 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.015 | mm | 0.0161 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.914 | mm | 0.0393 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -35.705 | mm | 0.286 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.639 | mm | 0.0131 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.369 | mm | 0.011 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.36 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, focal lengths of the elements, number of surfaces.
- The aperture stop stands 0.187 mm behind the vertex of surface 1 (St to R1 d0 = -0.187). The focal
  lengths are those of Table 1 (Embodiment 1).
- **Doubtful value** `f_element2` (calculated -4.96752): table 1 prints -4.914, the prescription
  gives -4.968 (about 1% off; the patent's own inconsistency).
