# Miniature camera lens, 6 elements, 3.287 mm, f/2.15

- lens: US11209625B2/embodiment-3
- source: US11209625B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.287
- f_number: 2.15
- half_field_deg: 44.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.287 mm at f/2.15, with a half field
of 44.76 degrees.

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
- Half field: 44.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.941 | 0.382 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 13.645 | 0.15 | air | 2 in the patent, asphere |
| 4 | -25.123 | 0.288 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -27.964 | 0.051 | air | 4 in the patent, asphere |
| 6 | 9.003 | 0.255 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 5.657 | 0.303 | air | 6 in the patent, asphere |
| 8 | -3.775 | 0.444 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.951 | 0.226 | air | 8 in the patent, asphere |
| 10 | -0.766 | 0.266 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.074 | 0.017 | air | 10 in the patent, asphere |
| 12 | 1.045 | 0.841 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.028 | 1.054 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.3727 | -7.3335E-02 | -8.6929E-02 | 1.0722E-01 | -2.3316E-01 | -5.0114E-01 | 1.5266E+00 | -1.2079E+00 |
| 3 | -114.62 | -6.6521E-02 | -1.2487E-02 | -1.2322E-01 | 4.6414E-02 | -3.1883E-01 | 9.0214E-01 | -8.7611E-01 |
| 4 | 693.06 | 2.0256E-02 | 5.0433E-03 | 5.5788E-02 | -2.459E-01 | -7.7699E-01 | 2.4214E+00 | -2.1348E+00 |
| 5 | -94.289 | -5.7238E-02 | -6.1792E-02 | -3.4883E-02 | 2.934E-02 | -2.0565E-01 | 2.277E-01 | -1.2795E-01 |
| 6 | -7.1847 | -1.8427E-01 | -1.2502E-01 | -6.4255E-02 | 1.7185E-01 | 2.0602E-01 | 1.8836E-03 | -1.3661E-01 |
| 7 | -13.447 | -6.2213E-02 | -9.3754E-02 | 6.8543E-04 | 8.7107E-02 | 3.2725E-02 | -6.1982E-02 | 4.209E-02 |
| 8 | -10.385 | -1.0615E-01 | 2.9249E-02 | -1.938E-02 | -6.8995E-02 | -1.324E-02 | 8.7337E-02 | -1.7028E-02 |
| 9 | 1.4535 | -1.0245E-01 | 5.6518E-02 | 1.5514E-02 | -5.2761E-04 | 8.8711E-03 | 7.0134E-03 | -7.7098E-04 |
| 10 | -5.7701 | -1.3487E-02 | 3.3703E-04 | 1.1647E-02 | -9.5999E-05 | -4.9058E-03 | -1.4524E-03 | 9.2075E-04 |
| 11 | -4.0384 | 5.1759E-02 | -1.4561E-02 | -1.8252E-03 | 3.8469E-04 | 3.711E-04 | -7.534E-06 | -4.6971E-05 |
| 12 | -7.5758 | -6.8837E-02 | 1.0579E-02 | 8.2308E-05 | -4.6638E-05 | -4.7931E-06 | -1.8897E-06 | 2.9017E-07 |
| 13 | -4.6518 | -3.8677E-02 | 7.1671E-03 | -9.6674E-04 | 4.9915E-05 | -8.5745E-08 | -1.4224E-08 | -3.5648E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.287 | mm | 0.0131 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.76 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
