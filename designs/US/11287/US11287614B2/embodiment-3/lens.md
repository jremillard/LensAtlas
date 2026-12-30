# Miniature camera lens, 6 elements, 3.585 mm, f/1.87

- lens: US11287614B2/embodiment-3
- source: US11287614B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.585
- f_number: 1.87
- half_field_deg: 41.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.585 mm at f/1.87, with a half field
of 41.41 degrees.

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
- Half field: 41.405 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.059 | air | stop in the patent, stop |
| 2 | 4.895 | 0.272 | 1.5463 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 101.548 | 0.06 | air | 2 in the patent, asphere |
| 4 | 1.973 | 0.25 | 1.6782 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.869 | 0.369 | air | 4 in the patent, asphere |
| 6 | 19.019 | 0.596 | 1.5467 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 14.005 | 0.052 | air | 6 in the patent, asphere |
| 8 | 5.662 | 0.303 | 1.6782 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.813 | 0.228 | air | 8 in the patent, asphere |
| 10 | 5.395 | 0.502 | 1.5467 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.563 | 0.439 | air | 10 in the patent, asphere |
| 12 | 4.002 | 0.432 | 1.5461 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.019 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.896 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 7.0734 | 3.1627E-03 | -9.27E-03 | -1.2503E-01 | 3.058E-01 | -3.4447E-01 | 1.6382E-01 | -2.583E-02 |
| 3 | -689950 | -1.8421E-01 | 4.0195E-01 | -5.1346E-01 | 3.466E-01 | -1.425E-01 | 4.0353E-02 | -8.375E-03 |
| 4 | -4.0209 | -3.3886E-01 | 5.2729E-01 | -4.7167E-01 | 6.6424E-02 | 2.3684E-01 | -4.4739E-02 | -5.5259E-02 |
| 5 | -2.917 | -2.4812E-01 | 3.2215E-01 | -6.7413E-01 | 1.6325E+00 | -2.273E+00 | 1.6076E+00 | -2.9881E-01 |
| 6 | 368.18 | -5.3681E-02 | -1.3122E-01 | 2.9411E-01 | -8.622E-01 | 1.5533E+00 | -1.4421E+00 | 4.5337E-01 |
| 7 | -6052.1 | -3.5551E-01 | -1.8405E-01 | 1.1782E+00 | -2.4615E+00 | 2.4639E+00 | -1.1711E+00 | 1.9823E-01 |
| 8 | -348.1 | -5.2936E-01 | 1.7904E-01 | 1.0065E-01 | 5.7927E-01 | -1.9012E+00 | 1.8775E+00 | -6.0095E-01 |
| 9 | -40.913 | -3.4281E-01 | 2.7327E-02 | 3.4907E-01 | -4.0868E-01 | 1.8106E-01 | -3.3969E-02 | 9.1228E-03 |
| 10 | 14.954 | -1.059E-02 | -1.5704E-01 | -5.985E-02 | 3.2894E-01 | -3.3143E-01 | 1.401E-01 | -2.1714E-02 |
| 11 | -3.6306 | 3.6313E-02 | -2.3296E-02 | -1.031E-01 | 1.5E-01 | -7.6726E-02 | 1.7882E-02 | -1.6513E-03 |
| 12 | -71.45 | -3.2196E-01 | 1.3054E-01 | 2.4672E-03 | -1.4631E-02 | 4.3098E-03 | -4.9067E-04 | 1.3157E-05 |
| 13 | -5.1289 | -1.7526E-01 | 1.1739E-01 | -4.9906E-02 | 1.3854E-02 | -2.4066E-03 | 2.357E-04 | -9.8616E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.585 | mm | 0.0143 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.405 deg | 3.226 | mm | 0.0645 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.
