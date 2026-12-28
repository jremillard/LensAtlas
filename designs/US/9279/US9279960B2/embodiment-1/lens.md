# Miniature camera lens, 6 elements, 4.06 mm, f/2.1

- lens: US9279960B2/embodiment-1
- source: US9279960B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2.1
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile terminal". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.06 mm at f/2.1, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop |
| 2 | 1.604 | 0.623 | 1.544 / 55.9 | element 1, asphere |
| 3 | -90.994 | 0.053 | air | asphere |
| 4 | 3.931 | 0.22 | 1.65 / 21.5 | element 2, asphere |
| 5 | 1.859 | 0.638 | air | asphere |
| 6 | 76.158 | 0.263 | 1.65 / 21.5 | element 3, asphere |
| 7 | 35.815 | 0.247 | air | asphere |
| 8 | -2.427 | 0.373 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.682 | 0.05 | air | asphere |
| 10 | -62.651 | 0.66 | 1.544 / 55.9 | element 5, asphere |
| 11 | -46.904 | 0.05 | air | asphere |
| 12 | 1.469 | 0.8 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.314 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.89864 | -2.4137E-02 | -2.9517E-02 | 5.0387E-02 | -1.5664E-01 | 1.6846E-01 | -8.1861E-02 | 0 |
| 3 | -1 | -9.207E-03 | 4.9862E-02 | -1.7101E-02 | -1.3246E-01 | 1.6661E-01 | -7.1093E-02 | 0 |
| 4 | -1 | -7.9791E-02 | 1.358E-01 | -3.4163E-03 | -2.2636E-01 | 2.5327E-01 | -8.6633E-02 | 0 |
| 5 | -3.1321 | -1.3593E-02 | 8.9677E-02 | 7.3806E-02 | -2.1878E-01 | 1.9017E-01 | -3.6292E-02 | 0 |
| 6 | -1 | -8.8211E-02 | -1.5335E-01 | 3.2134E-01 | -5.6909E-01 | 5.0951E-01 | -1.6958E-01 | -6.7115E-03 |
| 7 | 1 | -3.6767E-02 | -1.625E-01 | 2.597E-01 | -3.0285E-01 | 2.0852E-01 | -6.7254E-02 | 8.0234E-03 |
| 8 | -8.7444 | -1.0728E-01 | 9.9985E-02 | -3.927E-02 | 8.8434E-03 | -3.8398E-04 | -1.2074E-04 | 0 |
| 9 | 0.45978 | -1.0598E-01 | 1.4312E-01 | -1.5231E-01 | 1.3031E-01 | -5.8127E-02 | 1.1923E-02 | -8.6018E-04 |
| 10 | 3 | 1.2833E-01 | -1.6547E-01 | 1.0632E-01 | -4.7777E-02 | 1.2578E-02 | -1.361E-03 | 0 |
| 11 | 1.8346 | 3.4333E-02 | -2.8216E-02 | -9.0163E-03 | 1.2159E-02 | -4.9504E-03 | 9.7256E-04 | -7.5608E-05 |
| 12 | -5.766 | -7.6475E-02 | -1.2132E-02 | 1.6196E-02 | -4.5786E-03 | 6.2229E-04 | -4.2178E-05 | 1.1379E-06 |
| 13 | -3.105 | -8.5138E-02 | 2.7223E-02 | -7.463E-03 | 1.6209E-03 | -2.3123E-04 | 1.7864E-05 | -5.5815E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.66 | mm | 0.0453 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -104.22 | mm | 0.834 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -96.59 | mm | 0.773 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 337.96 | mm | 2.7 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 28.94 | mm | 0.232 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
