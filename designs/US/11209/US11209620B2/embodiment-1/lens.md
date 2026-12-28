# Miniature camera lens, 6 elements, 3.395 mm, f/2

- lens: US11209620B2/embodiment-1
- source: US11209620B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.395
- f_number: 2
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.395 mm at f/2, with a half field of
41.3 degrees.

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
- Half field: 41.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.757 | 0.215 | 1.8929 / 20.36 | 1 in the patent, element 1, asphere |
| 3 | 1.4 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.48 | 0.455 | 1.713 / 53.87 | 3 in the patent, element 2, asphere |
| 5 | 4.573 | 0.181 | air | 4 in the patent, asphere |
| 6 | 3.473 | 0.221 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 3.457 | 0.214 | air | 6 in the patent, asphere |
| 8 | -6.499 | 0.498 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.284 | 0.243 | air | 8 in the patent, asphere |
| 10 | -0.896 | 0.333 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.292 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.518 | 0.954 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.385 | 0.835 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.55995 | -1.105E-01 | -3.819E-03 | -3.4714E-02 | -1.4638E-02 | -4.3649E-02 | 7.3273E-02 | -1.6735E-02 |
| 3 | -3.7729 | -1.6514E-01 | 1.5945E-01 | -1.1344E-01 | -2.9159E-01 | 1.4105E-01 | 3.9431E-01 | -2.865E-01 |
| 4 | 0.89239 | -2.399E-01 | 3.0926E-01 | -1.8608E-01 | -1.7053E-01 | 1.1112E-01 | 1.8102E-01 | -1.6871E-01 |
| 5 | -31.623 | -4.228E-02 | 4.4711E-02 | 7.007E-02 | -1.4338E-03 | -5.7047E-02 | -1.2755E-01 | 7.4477E-02 |
| 6 | -10.641 | -2.1534E-01 | -3.4088E-02 | -3.7327E-02 | 1.5231E-01 | 9.5756E-02 | -1.4064E-01 | -3.3909E-02 |
| 7 | -5.6302 | -1.027E-01 | -4.1327E-02 | 1.1375E-01 | 8.8414E-02 | -2.3565E-02 | -5.0612E-02 | 3.2303E-02 |
| 8 | 0 | -8.2984E-02 | 5.4465E-02 | 2.2549E-02 | 3.4759E-02 | 1.9369E-02 | -5.5674E-02 | -7.3085E-04 |
| 9 | 2.4717 | -6.7329E-02 | 4.884E-02 | 2.4136E-02 | 9.9146E-03 | 6.8414E-03 | 3.047E-03 | -7.7866E-03 |
| 10 | -4.9766 | -8.3576E-02 | 1.2908E-02 | -9.5019E-03 | -1.419E-03 | 2.1542E-03 | 2.0599E-04 | 9.5894E-04 |
| 11 | -3.4781 | 1.1106E-02 | -2.2984E-02 | 3.234E-03 | 1.3612E-03 | 3.3701E-04 | 1.4326E-04 | -6.3966E-05 |
| 12 | -11.033 | -9.3291E-02 | 1.7272E-02 | 2.2097E-05 | -1.0869E-04 | -6.014E-07 | -4.469E-06 | 6.3752E-07 |
| 13 | -5.6291 | -4.2317E-02 | 8.2991E-03 | -1.2535E-03 | 7.0052E-05 | -1.5528E-06 | 1.9359E-07 | 9.0279E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.395 | mm | 0.0136 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.305 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
