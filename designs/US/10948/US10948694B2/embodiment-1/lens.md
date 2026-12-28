# Miniature camera lens, 6 elements, 3.606 mm, f/2.2

- lens: US10948694B2/embodiment-1
- source: US10948694B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.606
- f_number: 2.2
- half_field_deg: 39.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.606 mm at f/2.2, with a half field of
39.28 degrees.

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
- Half field: 39.285 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.564 | 0.215 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.217 | 0.055 | air | 2 in the patent, asphere |
| 4 | 1.575 | 0.496 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.929 | 0.154 | air | 4 in the patent, asphere |
| 6 | 1.999 | 0.232 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 2.651 | 0.371 | air | 6 in the patent, asphere |
| 8 | -5.176 | 0.39 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.362 | 0.304 | air | 8 in the patent, asphere |
| 10 | -0.821 | 0.275 | 1.7174 / 29.52 | 9 in the patent, element 5, asphere |
| 11 | -1.167 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.578 | 1.039 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.383 | 0.828 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.83738 | -1.0363E-01 | 4.6663E-02 | -9.6755E-02 | -2.9131E-02 | 5.8886E-02 | 1.361E-01 | -1.4813E-01 |
| 3 | -1.776 | -1.1501E-01 | 2.1569E-01 | -2.2015E-01 | -3.2806E-01 | 2.9104E-01 | 5.6169E-01 | -5.4023E-01 |
| 4 | 1.1058 | -1.4906E-01 | 2.0887E-01 | -2.3059E-01 | -1.8208E-01 | 1.2656E-01 | 2.6122E-01 | -1.99E-01 |
| 5 | -398 | -1.4706E-01 | 5.6682E-02 | -1.754E-03 | 3.4671E-02 | -1.0019E-01 | -9.1601E-02 | 1.798E-01 |
| 6 | -3.4101 | -1.9445E-01 | 1.7104E-03 | -6.4036E-02 | 1.452E-01 | 8.5448E-03 | -3.0363E-01 | 2.778E-01 |
| 7 | -0.69362 | -8.8342E-02 | -1.2845E-01 | 2.4773E-02 | 1.2532E-01 | -1.0729E-01 | -9.0644E-02 | 1.0835E-01 |
| 8 | 0 | -1.4588E-01 | 7.3824E-03 | -6.6008E-02 | -2.7436E-02 | 4.474E-02 | 2.1147E-02 | -4.1069E-02 |
| 9 | 3.2864 | -1.2567E-01 | 2.497E-02 | 1.7948E-02 | -1.7136E-02 | 6.9363E-03 | 1.0003E-02 | 5.8468E-03 |
| 10 | -4.564 | -8.2085E-02 | -9.2994E-03 | -2.0737E-02 | 1.0752E-02 | 6.7469E-03 | -9.2229E-03 | 4.9221E-04 |
| 11 | -4.1882 | 3.3332E-03 | -2.5455E-02 | 3.475E-03 | 2.2124E-03 | 7.6534E-04 | 3.8187E-04 | -1.4561E-04 |
| 12 | -12.426 | -1.1026E-01 | 1.9368E-02 | 4.393E-04 | -4.0455E-05 | -2.7553E-05 | -1.8697E-05 | 3.8906E-06 |
| 13 | -5.6953 | -4.466E-02 | 9.4992E-03 | -1.5534E-03 | 1.0205E-04 | -9.0335E-07 | -2.3685E-07 | 4.0089E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.606 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.285 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
