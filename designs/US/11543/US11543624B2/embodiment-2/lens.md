# Miniature camera lens, 6 elements, 3.398 mm, f/2.35

- lens: US11543624B2/embodiment-2
- source: US11543624B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.398
- f_number: 2.35
- half_field_deg: 43.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.398 mm at f/2.35, with a half field
of 43.55 degrees.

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
- Half field: 43.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop in the patent, stop |
| 2 | 2.726 | 0.293 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 6.321 | 0.201 | air | 2 in the patent, asphere |
| 4 | -18.904 | 0.372 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -19.47 | 0.095 | air | 4 in the patent, asphere |
| 6 | -9.056 | 0.584 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 34.159 | 0.098 | air | 6 in the patent, asphere |
| 8 | -9.939 | 0.594 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.817 | 0.454 | air | 8 in the patent, asphere |
| 10 | -0.864 | 0.218 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.044 | 0.061 | air | 10 in the patent, asphere |
| 12 | 1.138 | 0.771 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.092 | 1.587 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 11.832 | 5.3926E-02 | -2.2089E-01 | 1.3688E+00 | -2.0277E+00 | -8.4325E+00 | 3.0099E+01 | -2.793E+01 |
| 3 | 77.633 | 1.4231E-01 | 2.187E-01 | -7.568E-01 | 9.8484E-01 | 2.1727E-01 | 1.2013E+00 | -8.2164E+00 |
| 4 | 625.54 | 3.6653E-02 | -8.1728E-02 | -3.0428E-02 | -3.6521E-01 | -2.4643E-01 | 2.9922E+00 | -6.6991E+00 |
| 5 | 111.56 | -1.2771E-01 | -1.5361E-01 | -1.082E-01 | 1.389E-01 | -9.1608E-02 | 2.7149E-01 | 2.3067E-02 |
| 6 | 115.79 | -1.5462E-01 | -1.6758E-01 | -7.5239E-02 | 1.3377E-01 | 4.0808E-03 | -8.7963E-02 | 6.4436E-01 |
| 7 | -8905.8 | -5.0329E-02 | -6.8765E-02 | -2.0444E-02 | 2.1819E-02 | 5.8324E-03 | -4.3672E-02 | 3.2715E-02 |
| 8 | -80.332 | -9.2685E-02 | 2.6489E-02 | 1.2101E-03 | -4.5933E-02 | -2.4857E-02 | 8.7707E-02 | -1.4674E-02 |
| 9 | 1.1001 | -1.3775E-01 | 5.9495E-02 | 1.5879E-02 | -3.2016E-03 | 4.2881E-03 | 3.6656E-03 | 1.5207E-04 |
| 10 | -4.4945 | 5.9752E-03 | -9.9697E-03 | 1.0593E-02 | 5.2447E-04 | -4.459E-03 | -1.7408E-03 | 1.7925E-03 |
| 11 | -4.2647 | 5.8233E-02 | -1.0702E-02 | -8.3088E-04 | 3.6146E-04 | 1.9548E-04 | 4.2436E-05 | -2.4221E-05 |
| 12 | -3.1691 | -4.8162E-02 | 6.5651E-03 | 1.2088E-04 | -1.9864E-05 | -4.0033E-06 | -2.4666E-06 | 4.6296E-07 |
| 13 | -2.8545 | -4.0526E-02 | 8.3141E-03 | -9.8755E-04 | 5.8208E-05 | 4.405E-07 | -2.3902E-08 | -2.5948E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -2.9662E-03 | -4.9854E-03 |
| 9 | 1.0644E-03 | 1.464E-03 |
| 10 | -4.5339E-05 | -1.0474E-04 |
| 11 | -1.2242E-06 | -1.5273E-06 |
| 12 | 8.0414E-09 | -4.0011E-09 |
| 13 | -3.9963E-10 | 1.225E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.398 | mm | 0.0136 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.555 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
