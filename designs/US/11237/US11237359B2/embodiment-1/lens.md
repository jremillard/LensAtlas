# Wide-angle lens, 6 elements, 3.226 mm, f/2

- lens: US11237359B2/embodiment-1
- source: US11237359B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.226
- f_number: 2
- half_field_deg: 45.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.226 mm at f/2, with a half field of 45.05
degrees.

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
- Half field: 45.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.104 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.319 | 0.035 | air | 2 in the patent, asphere |
| 4 | 2.398 | 0.412 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 15.856 | 0.18 | air | 4 in the patent, asphere |
| 6 | 2.875 | 0.23 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.892 | 0.327 | air | 6 in the patent, asphere |
| 8 | -4.4 | 0.425 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.959 | 0.196 | air | 8 in the patent, asphere |
| 10 | -0.76 | 0.299 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.214 | 0.039 | air | 10 in the patent, asphere |
| 12 | 1.035 | 0.891 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.114 | 0.936 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1568 | -7.2875E-02 | 3.3603E-02 | -1.6145E-01 | 5.3358E-02 | 1.0326E-01 | 3.1309E-04 | -1.226E-01 |
| 3 | 1.4021 | -1.226E-02 | 1.6171E-02 | -3.0419E-01 | -1.0593E-01 | 3.2723E-01 | 2.8781E-01 | -5.1854E-01 |
| 4 | 0.65264 | 4.8688E-02 | 1.6222E-02 | -2.2801E-01 | -1.4626E-01 | 1.2331E-01 | 2.5781E-01 | -3.4538E-01 |
| 5 | 0 | -1.3339E-01 | 6.7504E-02 | -2.0334E-01 | 2.7381E-02 | 1.0152E-01 | -1.1106E-01 | 6.3801E-02 |
| 6 | -5.8262 | -1.1424E-01 | -4.5043E-02 | -1.0909E-01 | 1.3167E-02 | 1.4635E-01 | 1.7379E-01 | -1.6371E-01 |
| 7 | 3.0177 | -4.8775E-02 | -9.5965E-02 | 1.9267E-04 | 6.4891E-02 | 6.4911E-03 | -1.1414E-02 | -1.0574E-03 |
| 8 | 0 | -1.3067E-01 | 3.5096E-02 | 2.2029E-02 | -1.7622E-02 | 3.1547E-03 | 8.6847E-02 | -8.0491E-02 |
| 9 | 1.4202 | -1.3105E-01 | 5.137E-02 | 2.428E-02 | 8.5318E-03 | 1.0189E-02 | 5.403E-03 | -9.5601E-04 |
| 10 | -5.6563 | -2.2534E-02 | -3.3569E-03 | 5.3855E-03 | -3.354E-04 | -3.9483E-03 | -1.6615E-03 | 1.3642E-04 |
| 11 | -5.0405 | 3.9753E-02 | -1.786E-02 | -9.5846E-04 | 4.6136E-04 | 2.401E-04 | 6.7627E-05 | -3.7355E-05 |
| 12 | -6.999 | -7.428E-02 | 1.1116E-02 | 1.1978E-04 | -4.7149E-05 | -5.171E-06 | -2.0478E-06 | 3.2915E-07 |
| 13 | -4.4423 | -3.9056E-02 | 6.7591E-03 | -9.4928E-04 | 5.3438E-05 | -4.9519E-07 | -7.5866E-08 | 6.675E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.226 | mm | 0.0129 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.045 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
