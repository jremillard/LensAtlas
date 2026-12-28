# Miniature camera lens, 6 elements, 4.59 mm, f/1.89

- lens: US9810880B2/embodiment-4
- source: US9810880B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.59
- f_number: 1.89
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.59 mm at f/1.89, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.425 | air | stop |
| 2 | 1.788 | 0.741 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.086 | 0.035 | air | asphere |
| 4 | infinity | 0.021 | air |  |
| 5 | 6.193 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 6 | 2.642 | 0.308 | air | asphere |
| 7 | 4.69 | 0.367 | 1.544 / 55.9 | element 3, asphere |
| 8 | 8.499 | 0.282 | air | asphere |
| 9 | 7.178 | 0.33 | 1.639 / 23.5 | element 4, asphere |
| 10 | 6.008 | 0.446 | air | asphere |
| 11 | -64.372 | 0.701 | 1.544 / 55.9 | element 5, asphere |
| 12 | -1.3 | 0.29 | air | asphere |
| 13 | -2.509 | 0.404 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.88 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.0269 | 1.7161E-01 | -1.4641E-01 | 1.5051E-01 | -1.211E-01 | 6.0311E-02 | -1.4267E-02 | 0 |
| 3 | -74.61 | -1.8972E-01 | 4.5034E-01 | -5.6805E-01 | 3.7667E-01 | -9.1365E-02 | -2.9596E-02 | 1.482E-02 |
| 5 | -13.731 | -3.1522E-01 | 7.9392E-01 | -1.1064E+00 | 9.3896E-01 | -4.3708E-01 | 8.3944E-02 | 0 |
| 6 | -3.2266 | -1.482E-01 | 3.9252E-01 | -4.669E-01 | 3.1291E-01 | -7.5864E-02 | -2.9137E-03 | 0 |
| 7 | -82.589 | 1.658E-02 | -9.5029E-02 | 9.2375E-02 | -3.3435E-02 | -9.6619E-02 | 1.344E-01 | -4.4414E-02 |
| 8 | -10.021 | -1.2462E-01 | 2.4765E-01 | -5.4489E-01 | 6.9096E-01 | -5.4564E-01 | 2.4632E-01 | -4.4914E-02 |
| 9 | -18.174 | -1.3485E-01 | -1.8037E-02 | 1.9753E-01 | -2.8588E-01 | 1.7122E-01 | -3.6861E-02 | 0 |
| 10 | -5.673 | -1.0099E-01 | -8.1708E-02 | 2.3602E-01 | -2.6032E-01 | 1.4955E-01 | -4.2485E-02 | 4.6744E-03 |
| 11 | -99 | 2.401E-02 | -5.8911E-02 | 1.8865E-02 | 1.0002E-03 | -5.0579E-03 | 1.9682E-03 | -2.2231E-04 |
| 12 | -4.7327 | 6.1338E-02 | -6.579E-02 | 2.3906E-02 | -5.5707E-03 | 1.3026E-03 | -2.1508E-04 | 1.4314E-05 |
| 13 | -27.352 | -4.9362E-02 | -3.5616E-02 | 2.7124E-02 | -6.9693E-03 | 8.9929E-04 | -5.9138E-05 | 1.5854E-06 |
| 14 | -9.5634 | -6.1926E-02 | 1.7655E-02 | -3.8227E-03 | 5.3389E-04 | -5.0235E-05 | 2.8351E-06 | -6.3544E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.59 | mm | 0.0184 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.95 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.6 | mm | 0.149 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -64.79 | mm | 0.518 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.91 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
