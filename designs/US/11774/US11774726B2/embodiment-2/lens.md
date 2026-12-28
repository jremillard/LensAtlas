# Miniature camera lens, 6 elements, 7.891 mm, f/2

- lens: US11774726B2/embodiment-2
- source: US11774726B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.891
- f_number: 2
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 7.891 mm at f/2, with a half
field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.127 | air | stop in the patent, stop |
| 2 | 2.084 | 1.491 | 1.456 / 89.6 | 1 in the patent, element 1, asphere |
| 3 | -60.23 | 0.291 | air | 2 in the patent, asphere |
| 4 | 15.381 | 0.35 | 1.5661 / 37.71 | 3 in the patent, element 2, asphere |
| 5 | 8.11 | 0.384 | air | 4 in the patent, asphere |
| 6 | -4.75 | 0.35 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 15.752 | 0.232 | air | 6 in the patent, asphere |
| 8 | 5.224 | 0.35 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 14.453 | 1.058 | air | 8 in the patent, asphere |
| 10 | 16.981 | 0.516 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 4.415 | 0.61 | air | 10 in the patent, asphere |
| 12 | -29.803 | 0.768 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | 500 | 0.25 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.631 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10887 | -1.288E-03 | -1.1845E-03 | 1.2073E-03 | -1.0278E-03 | 4.4037E-04 | -1.0488E-04 | 8.9514E-06 |
| 3 | 99 | 6.1832E-03 | 4.2045E-04 | -1.544E-03 | 6.3924E-04 | -1.3303E-04 | 1.587E-05 | -1.0867E-06 |
| 4 | 84.037 | 1.0405E-03 | 1.4144E-02 | -1.3358E-02 | 7.6384E-03 | -2.1581E-03 | 1.2834E-04 | 1.557E-04 |
| 5 | -4.9811 | -5.3231E-03 | 2.8197E-02 | -1.983E-02 | 8.6601E-03 | -5.3161E-03 | 7.8896E-03 | -6.8862E-03 |
| 6 | 7.5474 | 3.6571E-05 | 8.5911E-02 | -1.1804E-01 | 9.8614E-02 | -5.7119E-02 | 2.3499E-02 | -6.3091E-03 |
| 7 | -99 | -6.7009E-02 | 1.7197E-01 | -2.444E-01 | 2.4854E-01 | -1.9897E-01 | 1.1579E-01 | -4.4123E-02 |
| 8 | 6.8198 | -1.4053E-01 | 7.8331E-02 | -5.4199E-02 | -2.54E-02 | 7.8942E-02 | -8.5239E-02 | 5.1813E-02 |
| 9 | -20.122 | -7.0364E-02 | 1.3991E-02 | 2.0274E-02 | -5.8424E-02 | 6.243E-02 | -3.8754E-02 | 1.4375E-02 |
| 10 | 78.235 | -8.9104E-02 | 1.4776E-02 | -4.3026E-03 | 1.1123E-03 | -3.6503E-04 | 8.7628E-05 | -1.0912E-05 |
| 11 | 2.3601 | -8.1733E-02 | 2.0405E-02 | -8.399E-03 | 2.7542E-03 | -7.401E-04 | 1.445E-04 | -1.8221E-05 |
| 12 | -99 | -2.3846E-02 | 7.3174E-03 | -2.8957E-03 | 5.2104E-04 | -4.4641E-05 | 2.0502E-06 | -5.225E-08 |
| 13 | 99 | -3.0181E-02 | 6.9287E-03 | -2.0223E-03 | 4.1934E-04 | -6.3188E-05 | 7.1077E-06 | -5.7312E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.9591E-07 | -1.6593E-07 |
| 3 | 3.9463E-08 | -5.8696E-10 |
| 4 | -4.8272E-05 | 4.276E-06 |
| 5 | 2.9598E-03 | -5.0609E-04 |
| 6 | 9.3501E-04 | -5.5658E-05 |
| 7 | 9.4206E-03 | -8.3144E-04 |
| 8 | -1.7825E-02 | 2.6908E-03 |
| 9 | -2.827E-03 | 2.2226E-04 |
| 10 | 6.5478E-07 | -1.5202E-08 |
| 11 | 1.2716E-06 | -3.625E-08 |
| 12 | 6.9966E-10 | -3.855E-12 |
| 13 | 2.8927E-08 | -6.5194E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.891 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.5 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
