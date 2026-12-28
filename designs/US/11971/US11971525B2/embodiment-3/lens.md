# Miniature camera lens, 8 elements, 6.149 mm, f/1.86

- lens: US11971525B2/embodiment-3
- source: US11971525B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.149
- f_number: 1.86
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 6.149 mm at f/1.86, with a half field
of 23.7 degrees.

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
- Half field: 23.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.846 | air | stop in the patent, stop |
| 2 | 1.849 | 0.942 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 36.432 | 0.06 | air | 2 in the patent, asphere |
| 4 | 48.902 | 0.377 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -25.511 | 0.041 | air | 4 in the patent, asphere |
| 6 | 872985.222 | 0.24 | 1.6701 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 2.361 | 0.109 | air | 6 in the patent, asphere |
| 8 | 1.665 | 0.28 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 2.427 | 0.221 | air | 8 in the patent, asphere |
| 10 | 7.917 | 0.24 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 3.134 | 0.462 | air | 10 in the patent, asphere |
| 12 | -207.625 | 0.365 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -13.245 | 0.604 | air | 12 in the patent, asphere |
| 14 | 3.322 | 0.24 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 2.457 | 0.457 | air | 14 in the patent, asphere |
| 16 | -178.99 | 0.533 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 9.818 | 0.309 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.388 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.057049 | -9.9554E-03 | 2.8262E-03 | 2.1789E-03 | -7.9981E-03 | 7.038E-03 | -3.5516E-03 | 1.0963E-03 |
| 3 | 459.42 | 1.9418E-02 | 3.1455E-03 | -6.3428E-04 | -4.604E-04 | -1.7926E-04 | -2.4505E-05 | 1.9048E-05 |
| 4 | 665.47 | 2.7723E-02 | 9.3157E-04 | -5.8659E-04 | -6.2751E-05 | 1.6536E-04 | 6.4278E-05 | -1.6768E-05 |
| 5 | -857.87 | -3.1007E-02 | 3.4406E-02 | -1.8707E-02 | 1.1216E-02 | -7.6311E-03 | 5.2316E-03 | -2.2547E-03 |
| 6 | -675.79 | -1.6973E-02 | 3.1388E-02 | -1.3235E-02 | 1.2886E-02 | -1.8295E-02 | 1.5304E-02 | -7.1725E-03 |
| 7 | 1.3087 | -1.0597E-01 | 7.8106E-02 | -5.0579E-02 | 5.8139E-02 | -8.8326E-02 | 8.0264E-02 | -4.5513E-02 |
| 8 | -0.28725 | -1.5378E-01 | 3.0312E-02 | 1.5717E-02 | 1.475E-03 | -1.0408E-01 | 1.3609E-01 | -7.5955E-02 |
| 9 | -16.768 | 3.5495E-02 | -3.7607E-02 | -1.3955E-01 | 7.6193E-01 | -1.7179E+00 | 2.3057E+00 | -1.8412E+00 |
| 10 | -480.16 | -1.0268E-01 | 4.6657E-02 | 3.1579E-01 | -7.5278E-01 | 1.2091E+00 | -1.3811E+00 | 1.0368E+00 |
| 11 | -41.762 | -5.3259E-02 | 1.8076E-01 | -4.0144E-01 | 1.1668E+00 | -2.4723E+00 | 3.4178E+00 | -2.8981E+00 |
| 12 | 1000 | -1.0993E-01 | -6.2912E-02 | 2.577E-01 | -6.736E-01 | 1.0487E+00 | -1.0457E+00 | 6.6302E-01 |
| 13 | 91.872 | -9.8951E-02 | 3.5037E-02 | -9.0728E-02 | 1.8024E-01 | -2.4108E-01 | 2.0022E-01 | -9.7035E-02 |
| 14 | -49.049 | -1.4903E-01 | 2.2047E-03 | 8.3626E-02 | -2.7573E-01 | 3.3229E-01 | -2.0025E-01 | 6.5945E-02 |
| 15 | -23.487 | -1.9184E-01 | 1.9755E-01 | -2.1658E-01 | 1.0452E-01 | -4.1995E-03 | -1.5195E-02 | 6.1297E-03 |
| 16 | 290.06 | -3.0618E-01 | 4.2817E-01 | -3.7311E-01 | 2.0807E-01 | -7.5645E-02 | 1.8042E-02 | -2.7519E-03 |
| 17 | 17.18 | -2.9004E-01 | 3.2556E-01 | -2.6791E-01 | 1.5534E-01 | -6.2192E-02 | 1.6535E-02 | -2.7641E-03 |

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
| f | focal length |  | 6.149 | mm | 0.0246 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.695 deg | 2.75 | mm | 0.055 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
