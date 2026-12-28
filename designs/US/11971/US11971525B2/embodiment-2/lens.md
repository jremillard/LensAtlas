# Miniature camera lens, 8 elements, 6.14 mm, f/1.86

- lens: US11971525B2/embodiment-2
- source: US11971525B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.14
- f_number: 1.86
- half_field_deg: 23.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 6.14 mm at f/1.86, with a half field of
23.73 degrees.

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
- Half field: 23.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.843 | air | stop in the patent, stop |
| 2 | 1.862 | 0.948 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 28.909 | 0.06 | air | 2 in the patent, asphere |
| 4 | 32.557 | 0.394 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -8.467 | 0.03 | air | 4 in the patent, asphere |
| 6 | -58.733 | 0.24 | 1.6701 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 2.384 | 0.13 | air | 6 in the patent, asphere |
| 8 | 1.877 | 0.28 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 2.668 | 0.211 | air | 8 in the patent, asphere |
| 10 | 96.645 | 0.24 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 4.416 | 0.438 | air | 10 in the patent, asphere |
| 12 | -861.451 | 0.372 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -12.815 | 0.589 | air | 12 in the patent, asphere |
| 14 | 3.667 | 0.24 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 2.666 | 0.444 | air | 14 in the patent, asphere |
| 16 | -34.715 | 0.55 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 10.081 | 0.303 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.389 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.06367 | -8.93E-03 | 2.6799E-03 | 2.2823E-03 | -7.9993E-03 | 7.0315E-03 | -3.5488E-03 | 1.0969E-03 |
| 3 | 270.58 | 1.8266E-02 | 2.1752E-03 | -7.5123E-04 | -4.2062E-04 | -1.5122E-04 | -2.0117E-05 | 1.6477E-05 |
| 4 | 256.88 | 2.186E-02 | 1.6422E-03 | -3.2883E-04 | -7.2669E-05 | 1.2955E-04 | 5.8841E-05 | -1.4656E-05 |
| 5 | -212.16 | -2.6096E-02 | 3.4649E-02 | -1.9173E-02 | 1.1096E-02 | -7.6461E-03 | 5.2337E-03 | -2.2428E-03 |
| 6 | -295.37 | -1.535E-02 | 2.9515E-02 | -1.3225E-02 | 1.2931E-02 | -1.8301E-02 | 1.5313E-02 | -7.1631E-03 |
| 7 | 1.0296 | -1.1804E-01 | 8.0873E-02 | -5.2241E-02 | 5.7808E-02 | -8.7626E-02 | 8.0717E-02 | -4.5581E-02 |
| 8 | -0.19635 | -1.4735E-01 | 2.3129E-02 | 1.5315E-02 | 2.8731E-03 | -1.0326E-01 | 1.3623E-01 | -7.6024E-02 |
| 9 | -18.99 | 1.6307E-02 | -3.8173E-02 | -1.3073E-01 | 7.6394E-01 | -1.7215E+00 | 2.3029E+00 | -1.8391E+00 |
| 10 | -678.61 | -1.0321E-01 | 5.774E-02 | 3.1032E-01 | -7.5407E-01 | 1.2097E+00 | -1.3809E+00 | 1.0368E+00 |
| 11 | -65.447 | -3.5251E-02 | 1.7845E-01 | -4.0511E-01 | 1.1679E+00 | -2.4717E+00 | 3.4175E+00 | -2.8982E+00 |
| 12 | -720.26 | -9.9865E-02 | -6.1167E-02 | 2.5483E-01 | -6.7465E-01 | 1.0515E+00 | -1.0439E+00 | 6.605E-01 |
| 13 | 88.011 | -8.949E-02 | 3.2862E-02 | -9.0519E-02 | 1.8095E-01 | -2.4095E-01 | 1.9996E-01 | -9.7047E-02 |
| 14 | -60.341 | -1.4906E-01 | 2.4076E-03 | 8.4045E-02 | -2.7571E-01 | 3.323E-01 | -2.0025E-01 | 6.594E-02 |
| 15 | -28.09 | -1.9174E-01 | 1.9808E-01 | -2.1647E-01 | 1.0455E-01 | -4.2029E-03 | -1.5198E-02 | 6.1294E-03 |
| 16 | 156.97 | -3.0417E-01 | 4.2829E-01 | -3.7309E-01 | 2.0808E-01 | -7.5644E-02 | 1.8042E-02 | -2.7521E-03 |
| 17 | 17.949 | -2.9043E-01 | 3.2557E-01 | -2.679E-01 | 1.5534E-01 | -6.2192E-02 | 1.6535E-02 | -2.7641E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.0855E-04 | 1.6274E-05 |
| 3 | 4.7623E-08 | 8.8584E-08 |
| 4 | -4.1243E-07 | 4.5565E-07 |
| 5 | 5.0713E-04 | -4.9398E-05 |
| 6 | 1.7991E-03 | -1.879E-04 |
| 7 | 1.4357E-02 | -1.8305E-03 |
| 8 | 2.0702E-02 | -2.3292E-03 |
| 9 | 8.2002E-01 | -1.5658E-01 |
| 10 | -4.3297E-01 | 7.3589E-02 |
| 11 | 1.3611E+00 | -2.6869E-01 |
| 12 | -2.5368E-01 | 4.6198E-02 |
| 13 | 2.4147E-02 | -2.0995E-03 |
| 14 | -1.1336E-02 | 7.944E-04 |
| 15 | -1.0031E-03 | 6.2262E-05 |
| 16 | 2.4592E-04 | -9.8671E-06 |
| 17 | 2.6203E-04 | -1.0721E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.73 deg | 2.75 | mm | 0.055 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
