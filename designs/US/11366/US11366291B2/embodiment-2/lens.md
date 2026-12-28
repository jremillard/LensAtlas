# Miniature camera lens, 3 elements, 1.892 mm, f/2.44

- lens: US11366291B2/embodiment-2
- source: US11366291B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.892
- f_number: 2.44
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.892 mm at f/2.44, with a half field
of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.049 | air | stop in the patent, stop |
| 2 | 1.249 | 0.434 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -2.382 | 0.285 | air | 2 in the patent, asphere |
| 4 | -0.827 | 0.291 | 1.6449 / 22.54 | 3 in the patent, element 2, asphere |
| 5 | -4.008 | 0.227 | air | 4 in the patent, asphere |
| 6 | 0.661 | 0.606 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 0.965 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.236 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.54441 | -2.7306E-01 | -6.7196E-01 | -3.5562E+00 | -1.2227E+02 | 3.3734E+03 | -4.1472E+04 | 2.6566E+05 |
| 3 | 0.64037 | -8.2094E-01 | -3.1659E+00 | 8.678E+01 | -1.5487E+03 | 1.6029E+04 | -1.0045E+05 | 3.7533E+05 |
| 4 | 0.42371 | -2.0914E+00 | 2.3161E+01 | -2.153E+02 | 1.5941E+03 | -6.2987E+03 | 9.8218E+03 | 1.1054E+04 |
| 5 | 15.441 | -3.4527E+00 | 2.7527E+01 | -1.8527E+02 | 1.0463E+03 | -4.2118E+03 | 1.1911E+04 | -2.2529E+04 |
| 6 | -6.4038 | -3.611E-01 | -3.2388E-01 | 1.6094E+00 | -1.4654E+00 | -8.6233E-01 | 2.7518E+00 | -2.2627E+00 |
| 7 | -1.0336 | -5.5215E-01 | 1.5216E-01 | 4.4984E-01 | -7.7647E-01 | 6.4409E-01 | -3.2129E-01 | 9.6717E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -8.7331E+05 | 1.1452E+06 |
| 3 | -7.7015E+05 | 6.662E+05 |
| 4 | -5.8199E+04 | 5.5822E+04 |
| 5 | 2.5261E+04 | -1.2566E+04 |
| 6 | 8.4542E-01 | -1.2332E-01 |
| 7 | -1.602E-02 | 1.1036E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.892 | mm | 0.00757 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
