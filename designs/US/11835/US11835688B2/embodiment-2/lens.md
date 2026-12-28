# Miniature camera lens, 6 elements, 5.944 mm, f/1.91

- lens: US11835688B2/embodiment-2
- source: US11835688B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.944
- f_number: 1.91
- half_field_deg: 40.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.944 mm at f/1.91, with a half field
of 40.66 degrees.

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
- Half field: 40.665 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.513 | air | stop in the patent, stop |
| 2 | 2.413 | 0.86 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 15.216 | 0.411 | air | 2 in the patent, asphere |
| 4 | 316.308 | 0.303 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 6.124 | 0.313 | air | 4 in the patent, asphere |
| 6 | 9.686 | 0.484 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 10.744 | 0.187 | air | 6 in the patent, asphere |
| 8 | 6.244 | 0.427 | 1.5876 / 29.04 | 7 in the patent, element 4, asphere |
| 9 | 5.427 | 0.369 | air | 8 in the patent, asphere |
| 10 | 4.708 | 0.791 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -682.984 | 0.859 | air | 10 in the patent, asphere |
| 12 | 8.466 | 1.304 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 2.48 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.232 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.69095 | 1.5617E-03 | 1.794E-02 | -4.7902E-02 | 7.3815E-02 | -6.9428E-02 | 4.0253E-02 | -1.407E-02 |
| 3 | 41.386 | -4.4386E-03 | -1.0842E-02 | 3.3148E-02 | -6.2172E-02 | 7.046E-02 | -4.9355E-02 | 2.0778E-02 |
| 4 | 99 | 3.7648E-03 | 9.4838E-03 | 2.7823E-03 | -2.8626E-02 | 5.7947E-02 | -6.0274E-02 | 3.5138E-02 |
| 5 | 5.622 | 3.599E-03 | 3.1073E-02 | -6.3559E-02 | 1.1136E-01 | -1.2938E-01 | 9.9212E-02 | -4.7982E-02 |
| 6 | 38.057 | -1.9907E-02 | -1.7497E-02 | 6.0428E-02 | -1.5489E-01 | 2.1981E-01 | -1.8851E-01 | 9.6562E-02 |
| 7 | 10.231 | -4.4653E-02 | 4.1748E-02 | -4.721E-02 | 3.1318E-02 | -1.3987E-02 | 3.8151E-03 | -5.7756E-04 |
| 8 | 7.0083 | -1.0267E-01 | 8.2785E-02 | -7.3812E-02 | 5.2183E-02 | -2.7132E-02 | 9.7009E-03 | -2.1753E-03 |
| 9 | 4.335 | -1.11E-01 | 6.9236E-02 | -5.5128E-02 | 3.4618E-02 | -1.575E-02 | 4.9342E-03 | -9.7008E-04 |
| 10 | 1.7422 | -4.2926E-02 | 2.2005E-02 | -1.7354E-02 | 9.5237E-03 | -3.9338E-03 | 1.0974E-03 | -1.8849E-04 |
| 11 | 9.3855 | -1.3723E-02 | 8.7576E-03 | -2.2852E-03 | -1.4639E-04 | 1.8381E-04 | -3.9524E-05 | 4.1597E-06 |
| 12 | 1.7316 | -5.9434E-02 | 1.0029E-02 | -8.0265E-04 | 3.8249E-05 | -1.7686E-06 | 1.1444E-07 | -5.7311E-09 |
| 13 | -4.5624 | -2.5152E-02 | 5.5307E-03 | -9.5915E-04 | 1.2005E-04 | -1.0365E-05 | 5.7562E-07 | -1.9176E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.7144E-03 | -2.2229E-04 |
| 3 | -4.8153E-03 | 4.715E-04 |
| 4 | -1.0878E-02 | 1.3966E-03 |
| 5 | 1.3238E-02 | -1.5681E-03 |
| 6 | -2.7346E-02 | 3.3037E-03 |
| 7 | 4.4657E-05 | -2.3355E-06 |
| 8 | 2.7087E-04 | -1.4237E-05 |
| 9 | 1.056E-04 | -4.8307E-06 |
| 10 | 1.7831E-05 | -7.0595E-07 |
| 11 | -2.2547E-07 | 5.0779E-09 |
| 12 | 1.5099E-10 | -1.5754E-12 |
| 13 | 3.4599E-10 | -2.595E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.944 | mm | 0.0238 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.665 deg | 5.264 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
