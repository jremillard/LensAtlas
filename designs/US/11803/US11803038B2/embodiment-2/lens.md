# Miniature camera lens, 6 elements, 6.662 mm, f/2.22

- lens: US11803038B2/embodiment-2
- source: US11803038B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.662
- f_number: 2.22
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.662 mm at f/2.22, with a half
field of 16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.471 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.252 | 1.362 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -9.571 | 0.109 | air | asphere |
| 3 | 17.745 | 0.249 | 1.67 / 19.39 | element 2, asphere |
| 4 | 3.515 | 1.055 | air | asphere |
| 5 | -121.89 | 0.522 | 1.5346 / 55.69 | element 3, asphere |
| 6 | -185.273 | 0.549 | air | asphere |
| 7 | 8.249 | 0.307 | 1.5346 / 55.69 | element 4, asphere |
| 8 | 4.164 | 0.839 | air | asphere |
| 9 | -4.769 | 0.546 | 1.67 / 19.39 | element 5, asphere |
| 10 | -2.059 | 0.04 | air | asphere |
| 11 | -2.391 | 0.294 | 1.5346 / 55.69 | element 6, asphere |
| 12 | 42.771 | 0.207 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.35211 | 3.1943E-03 | 2.8415E-04 | 7.4875E-04 | -1.4831E-03 | 1.6524E-03 | -1.0823E-03 | 4.1896E-04 |
| 2 | -52.178 | -1.4086E-02 | 7.3153E-02 | -1.4009E-01 | 1.8E-01 | -1.6161E-01 | 9.8715E-02 | -3.8914E-02 |
| 3 | 91.614 | -4.721E-02 | 1.3831E-01 | -2.3246E-01 | 2.8377E-01 | -2.5252E-01 | 1.5708E-01 | -6.4448E-02 |
| 4 | -9.872 | 2.7031E-03 | 8.0643E-02 | -1.0996E-01 | 1.0728E-01 | -7.0346E-02 | 2.8735E-02 | -7.3276E-03 |
| 5 | -99 | 4.9621E-02 | 8.2344E-03 | -2.7699E-02 | 1.9104E-02 | -9.305E-03 | -1.0789E-02 | 1.8866E-02 |
| 6 | 99 | 2.8345E-02 | 1.3174E-02 | -4.0831E-02 | 1.327E-02 | 1.4343E-03 | -2.4333E-02 | 2.5502E-02 |
| 7 | 2.0396 | -1.7379E-01 | 3.938E-02 | 5.2202E-02 | -4.2267E-01 | 9.7689E-01 | -1.2556E+00 | 9.2308E-01 |
| 8 | -63.84 | -5.255E-02 | -1.0318E-01 | 2.5849E-01 | -4.8695E-01 | 6.4836E-01 | -5.6339E-01 | 3.0561E-01 |
| 9 | 4.0972 | -4.0986E-02 | 4.7208E-02 | -2.0965E-02 | -6.2965E-02 | 5.2466E-02 | 1.2466E-02 | -3.7663E-02 |
| 10 | -0.55648 | 9.6023E-02 | -2.7786E-01 | 4.9935E-01 | -6.3845E-01 | 5.1876E-01 | -2.6001E-01 | 7.666E-02 |
| 11 | -0.40416 | 1.9602E-01 | -6.5778E-01 | 9.1959E-01 | -8.5953E-01 | 5.859E-01 | -2.7617E-01 | 8.21E-02 |
| 12 | 10.145 | 7.8801E-02 | -3.1796E-01 | 3.5728E-01 | -2.2417E-01 | 8.7618E-02 | -2.1891E-02 | 3.3821E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.9726E-05 | 8.2053E-06 |
| 2 | 8.9102E-03 | -8.9863E-04 |
| 3 | 1.5733E-02 | -1.7346E-03 |
| 4 | 1.8235E-03 | -3.8765E-04 |
| 5 | -1.1191E-02 | 2.4298E-03 |
| 6 | -9.7835E-03 | 1.3327E-03 |
| 7 | -3.53E-01 | 5.4207E-02 |
| 8 | -9.045E-02 | 1.0909E-02 |
| 9 | 1.9068E-02 | -3.1506E-03 |
| 10 | -1.2074E-02 | 7.8646E-04 |
| 11 | -1.3578E-02 | 9.4494E-04 |
| 12 | -2.9355E-04 | 1.1056E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.662 | mm | 0.0266 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
