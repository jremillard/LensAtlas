# Miniature camera lens, 5 elements, 5.36 mm, f/2.2

- lens: US11796769B2/embodiment-2
- source: US11796769B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.36
- f_number: 2.2
- half_field_deg: 31.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.36 mm at f/2.2, with a half field
of 31.35 degrees.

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
- Half field: 31.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop in the patent, stop |
| 2 | 2.095 | 1.15 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -4.488 | 0.104 | air | 2 in the patent, asphere |
| 4 | -4.185 | 0.348 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 6.66 | 0.442 | air | 4 in the patent, asphere |
| 6 | 13.11 | 0.383 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | -80.359 | 0.15 | air | 6 in the patent, asphere |
| 8 | -2.732 | 0.545 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -2.151 | 1.039 | air | 8 in the patent, asphere |
| 10 | 12.86 | 0.688 | 1.5236 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 2.047 | 0.492 | air | 10 in the patent, asphere |
| 12 | infinity | 0.276 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.384 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0075971 | -8.4213E-03 | -3.59E-03 | -3.3073E-03 | 1.4888E-03 | -2.0093E-03 | 4.8446E-04 | -4.2991E-05 |
| 3 | -10.138 | 4.1878E-02 | -5.7645E-02 | 4.0791E-02 | -4.1031E-02 | 3.0016E-02 | -1.114E-02 | 1.5665E-03 |
| 4 | -21.6 | 1.0057E-01 | -8.9013E-02 | 9.5853E-02 | -9.6181E-02 | 7.0854E-02 | -2.6724E-02 | 4.0213E-03 |
| 5 | 28.729 | 5.475E-02 | -2.8093E-02 | 1.272E-02 | -4.4447E-03 | 9.7655E-04 | -1.1288E-04 | 5.1763E-06 |
| 6 | 0.15999 | -1.1482E-01 | 7.1959E-04 | 1.6473E-02 | -1.196E-01 | 1.4003E-01 | -8.1049E-02 | 2.0959E-02 |
| 7 | 90 | -1.331E-01 | 3.1734E-02 | 5.3641E-02 | -1.4623E-01 | 1.5692E-01 | -9.1396E-02 | 2.8607E-02 |
| 8 | -21.116 | -1.9994E-01 | 2.1539E-01 | -8.6325E-02 | 2.0437E-02 | -6.934E-03 | 2.5561E-03 | -3.7936E-04 |
| 9 | -1.1082 | -2.8741E-02 | 4.8028E-02 | -3.8899E-03 | -7.2026E-03 | 3.5281E-03 | -7.1372E-04 | 5.2524E-05 |
| 10 | 23.759 | -1.612E-01 | 8.1784E-02 | -3.2548E-02 | 8.115E-03 | -1.087E-03 | 7.0149E-05 | -1.647E-06 |
| 11 | -9.618 | -5.9625E-02 | 2.3339E-02 | -6.8179E-03 | 1.2077E-03 | -1.2734E-04 | 7.2457E-06 | -1.6292E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | -3.5185E-03 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.36 | mm | 0.0214 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.787 | mm | 0.0223 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.805 | mm | 0.0304 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.931 | mm | 0.135 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.917 | mm | 0.111 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.739 | mm | 0.0379 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.35 deg | 3.28 | mm | 0.0656 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -3.83909): table 13 f2 does not follow from the
  printed data (gives -3.84).
- **Doubtful value** `f_element3` (calculated 17.0796): table 13 f3 does not follow from the printed
  data (gives 17.08).
