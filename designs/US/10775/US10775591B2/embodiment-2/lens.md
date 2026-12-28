# Miniature camera lens, 6 elements, 4.164 mm, f/2.1

- lens: US10775591B2/embodiment-2
- source: US10775591B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.164
- f_number: 2.1
- half_field_deg: 40.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.164 mm at f/2.1, with a half field of
40.15 degrees.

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
- Half field: 40.145 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.193 | air | stop in the patent, stop |
| 2 | 2.387 | 0.235 | 1.4934 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.166 | 0.049 | air | 2 in the patent, asphere |
| 4 | 2.994 | 0.537 | 1.54 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 14.706 | 0.069 | air | 4 in the patent, asphere |
| 6 | 6.459 | 0.206 | 1.6063 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 3.566 | 0.44 | air | 6 in the patent, asphere |
| 8 | 10.034 | 0.319 | 1.9128 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -10.682 | 0.552 | air | 8 in the patent, asphere |
| 10 | -2.542 | 0.307 | 1.7094 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -3.858 | 0.644 | air | 10 in the patent, asphere |
| 12 | 1.834 | 0.899 | 1.5513 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.283437 | 0.526 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.319 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.4601 | 3.77324E-04 | -3.576735E-03 | -5.763145E-03 | 7.387177E-03 | -8.863443E-03 | 2.608203E-03 | -3.980022E-03 |
| 3 | 6.661 | -2.145562E-03 | -3.2310118E-02 | 3.7991152E-02 | 1.0452577E-02 | -1.1452943E-02 | -2.137281E-03 | -1.3621803E-02 |
| 4 | 2.8511 | 6.920952E-03 | -3.0249633E-02 | 1.5745197E-02 | 4.0384591E-02 | -2.6826581E-02 | -2.896118E-03 | 6.36085E-04 |
| 5 | -106.38 | -4.7471857E-02 | 2.1982052E-02 | -1.2763077E-01 | 7.2918845E-02 | 2.3278958E-02 | -9.287534E-03 | -2.974316E-03 |
| 6 | -20.239 | -1.3033508E-01 | 6.178068E-03 | -3.4151209E-02 | -2.3231866E-02 | 8.7706471E-02 | -3.1854931E-02 | 6.18918E-04 |
| 7 | -15.325 | -5.7165195E-02 | 3.4775403E-02 | -1.4559231E-01 | 1.8724488E-01 | -1.1915421E-01 | 3.5433862E-02 | -2.436936E-03 |
| 8 | 49.608 | 2.5635077E-02 | -3.3094188E-02 | 6.2165995E-02 | -5.930532E-02 | -3.870341E-03 | 2.5497059E-02 | -1.0403734E-02 |
| 9 | -256.12 | 4.5159009E-02 | -5.9943143E-02 | 1.2057522E-01 | -1.0620309E-01 | 3.7923276E-02 | -6.927782E-03 | 8.98942E-04 |
| 10 | -1.13 | 1.9415299E-01 | -2.8732929E-01 | 3.8876932E-01 | -4.3525016E-01 | 3.0662426E-01 | -1.1618161E-01 | 1.7446663E-02 |
| 11 | -94.572 | -8.4971626E-02 | 2.0851037E-01 | -2.6037119E-01 | 1.7407049E-01 | -6.5404837E-02 | 1.27E-02 | -9.84E-04 |
| 12 | -1.4585 | -8.4971626E-02 | 2.9356215E-02 | -3.433336E-03 | 3.96786E-06 | 3.87E-05 | 1.11E-06 | -5.52E-07 |
| 13 | -2.741 | -1.3258599E-01 | 1.6256194E-02 | -2.686997E-03 | 1.81068E-04 | 2.81E-06 | -6.21E-07 | 4.97E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.164 | mm | 0.0167 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.145 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
