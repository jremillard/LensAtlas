# Wide-angle lens, 6 elements, 2.82 mm, f/2.45

- lens: US9488802B2/embodiment-4
- source: US9488802B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.45
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system". It has
6 elements and 12 aspheric surfaces. The focal length is 2.82 mm at f/2.45, with a half field of 45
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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.066 | air | stop |
| 2 | 1.919 | 0.309 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.925 | 0.09 | air | asphere |
| 4 | 1.216 | 0.24 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.362 | 0.145 | air | asphere |
| 6 | 2.366 | 0.565 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.191 | 0.276 | air | asphere |
| 8 | -0.493 | 0.24 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.873 | 0.05 | air | asphere |
| 10 | 2.573 | 0.692 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.837 | 0.064 | air | asphere |
| 12 | -12.466 | 0.4 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.857 | 0.35 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.568 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1304 | -4.6085E-02 | 1.877E-01 | -4.9042E-01 | -8.1943E-01 | 4.3223E+00 | -6.203E+00 |
| 3 | -10 | -2.7025E-01 | 5.5202E-01 | -1.0988E+00 | -8.0919E-01 | 6.6949E-01 | -3.4243E-01 |
| 4 | -5.9733 | -2.3433E-01 | 5.4339E-01 | -1.5028E+00 | 3.9319E-01 | 2.6664E+00 | -7.5558E+00 |
| 5 | -6.3151 | -1.5238E-01 | 2.3689E-01 | -4.8038E-01 | 2.0965E-01 | -4.7043E-01 | 1.2032E-01 |
| 6 | -2.0594 | -1.5161E-01 | -3.3209E-02 | 2.6532E-02 | -2.1772E-01 | 6.4874E-02 | 1.9868E-02 |
| 7 | -9.9189 | 1.0883E-02 | -1.7866E-01 | 1.4862E-03 | -1.0334E-02 | 1.025E-02 | 1.7371E-02 |
| 8 | -2.0028 | 4.3067E-01 | -8.3071E-01 | 1.1445E+00 | -9.4459E-01 | 5.7702E-01 | -2.0758E-01 |
| 9 | -3.5513 | 1.6688E-01 | -2.4687E-01 | 3.4134E-01 | -2.4418E-01 | 1.1654E-01 | -2.8446E-02 |
| 10 | -24.274 | -1.6373E-01 | 1.7289E-01 | -9.1197E-02 | 1.649E-02 | 1.8546E-04 | -5.3761E-04 |
| 11 | -5.0525 | -4.2794E-02 | 1.1889E-02 | 1.0587E-01 | -8.6392E-02 | 2.5506E-02 | -2.726E-03 |
| 12 | -41.613 | -6.4527E-02 | 3.5162E-02 | -6.737E-03 | 1.9348E-04 | 1.004E-04 | -9.3161E-06 |
| 13 | -7.8941 | -7.8014E-02 | 2.7325E-02 | -6.8681E-03 | 1.0402E-03 | -1.2537E-04 | 9.5624E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 59.39 | mm | 0.475 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.22 | mm | 0.106 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.46 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
