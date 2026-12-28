# Miniature camera lens, 6 elements, 3.41 mm, f/2.4

- lens: US9335519B2/embodiment-3
- source: US9335519B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2.4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.41 mm at
f/2.4, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05912 | air | stop |
| 2 | 2.03774 | 0.504114 | 1.524 / 47.8 | element 1, asphere |
| 3 | -53.2299 | 0.050798 | air | asphere |
| 4 | 6.50028 | 0.3 | 1.575 / 47.8 | element 2, asphere |
| 5 | 4.0503 | 0.47039 | air | asphere |
| 6 | -1.72763 | 0.3 | 1.64 / 23.3 | element 3, asphere |
| 7 | -61.6424 | 0.067145 | air | asphere |
| 8 | 5.34394 | 0.865222 | 1.514 / 56.8 | element 4, asphere |
| 9 | -4.28118 | 0.243233 | air | asphere |
| 10 | -12.1187 | 1.19908 | 1.565 / 58 | element 5, asphere |
| 11 | -0.89933 | 0.050112 | air | asphere |
| 12 | 2.07544 | 0.47314 | 1.534 / 41.7 | element 6, asphere |
| 13 | 0.63011 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.532978 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.936588 | 5.90895E-03 | 1.69244E-02 | -6.12407E-02 | 2.97713E-02 | 9.78906E-02 | -1.34469E-01 |
| 3 | 19.33356 | 5.35827E-02 | -8.64894E-02 | -1.22063E-02 | -1.58699E-02 | 1.24832E-01 | -6.20907E-02 |
| 4 | 48.592119 | -8.9844E-02 | -9.91406E-02 | -4.88843E-02 | -4.04138E-03 | 1.59812E-01 | -7.2276E-02 |
| 5 | -43.590693 | -7.26602E-02 | -1.09722E-01 | -2.23991E-02 | 1.08221E-02 | 3.05786E-02 | -3.8937E-02 |
| 6 | 0.716691 | -5.71111E-02 | -6.64288E-02 | -9.24151E-02 | -8.325E-02 | -6.32016E-02 | -1.87632E-02 |
| 7 | -50 | -1.48507E-02 | 5.3703E-03 | -7.60089E-03 | -2.61979E-03 | -6.42978E-03 | 2.98043E-03 |
| 8 | 10.711384 | -7.32757E-02 | -1.32611E-02 | -9.14617E-04 | 1.55205E-04 | 1.75863E-03 | -3.97897E-03 |
| 9 | -4.804501 | -5.87424E-02 | -1.14501E-02 | 1.19484E-03 | -7.57506E-04 | 6.95375E-04 | -2.73595E-04 |
| 10 | 40.437904 | -4.87186E-02 | -1.59637E-03 | 1.05361E-02 | -6.56392E-04 | -6.07307E-04 | 8.94984E-05 |
| 11 | -3.109042 | -6.06828E-02 | 9.63587E-03 | 9.57497E-04 | -3.12971E-04 | 2.72536E-04 | -5.00824E-05 |
| 12 | -30.301182 | -3.35131E-02 | 6.27372E-03 | 5.44723E-04 | -1.09827E-03 | 3.13537E-04 | -3.13632E-05 |
| 13 | -3.660591 | -4.46215E-02 | 1.08334E-02 | -2.82853E-03 | 2.44451E-04 | 1.3023E-05 | -2.75434E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.757 | mm | 0.0301 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.564 | mm | 0.157 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.783 | mm | 0.0223 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.77 | mm | 0.0382 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.655 | mm | 0.0132 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.912 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3877 | mm | 0.0478 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.44742): the printed height is that without distortion.
