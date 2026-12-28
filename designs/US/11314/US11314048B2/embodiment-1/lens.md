# Miniature camera lens, 7 elements, 4.016 mm, f/2.2

- lens: US11314048B2/embodiment-1
- source: US11314048B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.016
- f_number: 2.2
- half_field_deg: 35.91
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.016 mm at f/2.2, with a half field of
35.91 degrees.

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
- Half field: 35.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop in the patent, stop |
| 2 | 2.007 | 0.407 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 4.679 | 0.376 | air | 2 in the patent, asphere |
| 4 | 7.082 | 0.221 | 1.7174 / 29.52 | 3 in the patent, element 2, asphere |
| 5 | 6.886 | 0.366 | air | 4 in the patent, asphere |
| 6 | -2.258 | 0.205 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -3.504 | 0.02 | air | 6 in the patent, asphere |
| 8 | 4.453 | 0.447 | 1.713 / 53.87 | 7 in the patent, element 4, asphere |
| 9 | -32.78 | 0.659 | air | 8 in the patent, asphere |
| 10 | 10.697 | 0.28 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | 15.839 | 0.147 | air | 10 in the patent, asphere |
| 12 | 1.943 | 0.262 | 1.5445 / 55.99 | 11 in the patent, element 6, asphere |
| 13 | 3.969 | 0.557 | air | 12 in the patent, asphere |
| 14 | -6.399 | 0.259 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 2.356 | 0.585 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5163 / 64.15 | 15 in the patent |
| 17 | infinity | 0.1 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20133 | 9.5703E-03 | 1.1154E-02 | 6.1651E-03 | 1.1451E-02 | -4.4578E-02 | 4.2338E-02 | -1.8307E-02 |
| 3 | 4.0007 | -1.2444E-03 | 1.7522E-02 | 2.1255E-02 | -5.2476E-02 | 2.6553E-02 | -4.5442E-02 | 1.7563E-02 |
| 4 | 42.639 | -9.6908E-02 | 3.0683E-02 | 2.6268E-02 | -1.5872E-01 | 2.05E-01 | -1.5067E-01 | 2.4269E-02 |
| 5 | -189.3 | -4.5496E-02 | -7.2287E-02 | 2.1635E-01 | -4.247E-01 | 5.855E-01 | -4.3294E-01 | 1.7956E-01 |
| 6 | 0 | -8.027E-02 | -7.5542E-02 | 1.4797E-01 | -5.0133E-02 | -2.6691E-02 | 8.8919E-02 | -1.2081E-03 |
| 7 | 0 | -8.2439E-02 | 5.9617E-02 | -2.0616E-02 | 6.5875E-02 | -1.6807E-01 | 1.4533E-01 | -3.6237E-02 |
| 8 | 9.9457 | -1.0385E-01 | 1.4994E-01 | -1.554E-01 | 9.9168E-02 | -5.4044E-02 | 2.6034E-02 | -5.881E-03 |
| 9 | 0 | -7.5502E-02 | 4.8518E-02 | -1.245E-02 | -5.0951E-03 | 1.4236E-02 | -1.2447E-02 | 4.6879E-03 |
| 10 | 30.206 | -7.6772E-02 | 1.5268E-02 | -3.1952E-02 | 2.5412E-02 | -1.0465E-02 | 2.8612E-03 | -3.5003E-04 |
| 11 | 87.227 | -1.7554E-01 | 1.0055E-01 | -4.1646E-02 | 1.1221E-02 | -4.9632E-04 | -2.0259E-04 | -1.6465E-05 |
| 12 | -2.6675 | -8.5429E-02 | -7.3461E-02 | 5.5833E-02 | -3.9918E-03 | -1.2247E-02 | 5.1183E-03 | -6.0571E-04 |
| 13 | 2.8183 | 5.4897E-02 | -2.2251E-01 | 1.8421E-01 | -8.4386E-02 | 2.1931E-02 | -2.983E-03 | 1.6225E-04 |
| 14 | 7.3407 | -2.5255E-01 | 1.5921E-01 | -3.8837E-02 | 1.671E-03 | 1.1919E-03 | -2.431E-04 | 1.4538E-05 |
| 15 | -11.3 | -1.7223E-01 | 1.172E-01 | -4.839E-02 | 1.2225E-02 | -1.8688E-03 | 1.5899E-04 | -5.8501E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.016 | mm | 0.0161 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.905 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
