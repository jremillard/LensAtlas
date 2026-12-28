# Miniature camera lens, 7 elements, 6.755 mm, f/2.27

- lens: US12386152B2/embodiment-3
- source: US12386152B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.755
- f_number: 2.27
- half_field_deg: 41.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.755 mm at f/2.27, with a half
field of 41.99 degrees.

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
- Half field: 41.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.368 | air | stop in the patent, stop |
| 2 | 2.799 | 0.671 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | -67.314 | 0.112 | air | 2 in the patent, asphere |
| 4 | -7.383 | 0.379 | 1.5346 / 55.69 | 3 in the patent, element 2, asphere |
| 5 | -7.032 | 0.05 | air | 4 in the patent, asphere |
| 6 | 22.139 | 0.342 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.566 | 0.069 | air | 6 in the patent, asphere |
| 8 | 5.206 | 0.406 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 12.183 | 0.444 | air | 8 in the patent, asphere |
| 10 | -12.987 | 0.746 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -6.388 | 0.963 | air | 10 in the patent, asphere |
| 12 | 20.185 | 1.33 | 1.5661 / 37.71 | 11 in the patent, element 6, asphere |
| 13 | 41.743 | 0.833 | air | 12 in the patent, asphere |
| 14 | -62.182 | 0.628 | 1.5438 / 56.03 | 13 in the patent, element 7, asphere |
| 15 | 3.626 | 0.503 | air | 14 in the patent, asphere |
| 16 | infinity | 0.211 | 1.5168 / 64.2 | 15 in the patent |
| 17 | infinity | 0.263 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.075329 | -4.2033E-03 | 1.9749E-03 | -5.2749E-03 | 4.2718E-03 | -2.0145E-03 | 4.2653E-04 | -2.4649E-05 |
| 3 | 0 | 7.5594E-03 | -7.465E-03 | 7.0345E-03 | -7.6229E-03 | 5.9177E-03 | -2.5091E-03 | 4.6506E-04 |
| 4 | 0 | 4.3999E-02 | -3.9857E-02 | 4.8937E-02 | -6.6995E-02 | 6.8677E-02 | -4.5756E-02 | 1.8646E-02 |
| 5 | 0 | 3.786E-02 | -3.5165E-02 | 1.472E-03 | 3.8146E-02 | -5.4824E-02 | 3.9456E-02 | -1.6127E-02 |
| 6 | 0 | -3.3808E-02 | 1.7952E-02 | -2.5394E-03 | 4.3636E-03 | -1.0065E-02 | 8.649E-03 | -3.7918E-03 |
| 7 | 0 | -3.2388E-02 | 1.0755E-02 | 8.2881E-03 | -2.2091E-02 | 3.1027E-02 | -2.6693E-02 | 1.343E-02 |
| 8 | 0 | 3.0121E-02 | -3.4746E-02 | 2.4066E-02 | -1.451E-02 | 8.774E-03 | -3.5709E-03 | 6.2205E-04 |
| 9 | 0 | 2.4011E-02 | -1.5427E-02 | 1.7352E-02 | -2.0211E-02 | 1.5008E-02 | -5.724E-03 | 8.0876E-04 |
| 10 | 0 | -1.3754E-02 | -1.8431E-02 | 3.1929E-02 | -3.9025E-02 | 2.5845E-02 | -9.2469E-03 | 1.404E-03 |
| 11 | 0 | -2.1624E-02 | -5.8826E-03 | 8.022E-03 | -7.4684E-03 | 3.5587E-03 | -9.0415E-04 | 9.6147E-05 |
| 12 | 0 | -1.9763E-02 | 5.1921E-03 | -9.5181E-03 | 7.2898E-03 | -3.4103E-03 | 9.8152E-04 | -1.7161E-04 |
| 13 | 0 | -1.7499E-03 | -2.3066E-03 | 9.6196E-05 | 1.1553E-04 | -3.706E-05 | 5.4534E-06 | -4.2272E-07 |
| 14 | 0 | -3.9835E-02 | 4.9937E-03 | -4.1625E-04 | 5.2547E-05 | -5.7905E-06 | 3.7895E-07 | -1.4019E-08 |
| 15 | -1 | -3.9954E-02 | 6.5722E-03 | -9.0776E-04 | 8.9761E-05 | -5.6775E-06 | 2.1355E-07 | -4.316E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | -4.2155E-03 | 4.1028E-04 |
| 5 | 3.5712E-03 | -3.341E-04 |
| 6 | 8.8524E-04 | -8.7607E-05 |
| 7 | -3.7079E-03 | 4.4802E-04 |
| 8 | 0 | 0 |
| 9 | 1.2569E-04 | -3.8304E-05 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 1.6653E-05 | -6.7925E-07 |
| 13 | 1.664E-08 | -2.6266E-10 |
| 14 | 2.744E-10 | -2.2177E-12 |
| 15 | 3.5949E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.755 | mm | 0.027 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.995 deg | 6.247 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
