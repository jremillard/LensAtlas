# Miniature camera lens, 6 elements, 4.432 mm, f/2.2

- lens: US10281680B1/embodiment-2
- source: US10281680B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.432
- f_number: 2.2
- half_field_deg: 41.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.432 mm at f/2.2, with a half field of
41.41 degrees.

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
- Half field: 41.415 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop in the patent, stop |
| 2 | 1.72 | 0.569 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 18.139 | 0.06 | air | 2 in the patent, asphere |
| 4 | 8.359 | 0.265 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.097 | 0.508 | air | 4 in the patent, asphere |
| 6 | -19.56 | 0.294 | 1.713 / 53.87 | 5 in the patent, element 3, asphere |
| 7 | -6.181 | 0.372 | air | 6 in the patent, asphere |
| 8 | -3.925 | 0.363 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -11.212 | 0.326 | air | 8 in the patent, asphere |
| 10 | 3.617 | 0.65 | 1.741 / 52.64 | 9 in the patent, element 5, asphere |
| 11 | -16.713 | 0.654 | air | 10 in the patent, asphere |
| 12 | -1.357 | 0.362 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -9.43 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.203 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.26796 | 4.3925E-03 | 3.4023E-03 | -2.9755E-02 | 1.3396E-04 | 6.165E-03 | 1.8804E-02 | -2.5052E-02 |
| 3 | 172 | -1.1261E-01 | 1.1677E-01 | -4.2998E-02 | -5.1838E-02 | 6.1149E-03 | 1.6459E-02 | -7.3753E-03 |
| 4 | 44.937 | -1.4244E-01 | 2.0478E-01 | -6.2466E-02 | -4.572E-02 | -6.2512E-03 | 1.6761E-02 | 4.5616E-03 |
| 5 | 4.8057 | -5.9279E-02 | 9.9941E-02 | -2.2536E-02 | 4.1848E-03 | -4.2393E-02 | 4.208E-02 | -1.2006E-02 |
| 6 | 0 | -1.0735E-01 | -2.1917E-02 | -8.2201E-03 | -1.812E-02 | 5.0296E-02 | 3.8681E-03 | -9.0548E-03 |
| 7 | -13.752 | -8.9141E-02 | -3.6656E-02 | 1.0084E-02 | 1.9426E-02 | -9.9389E-03 | 4.9408E-03 | 1.7754E-03 |
| 8 | -43.77 | -1.0875E-01 | 7.4749E-02 | -1.2219E-02 | -1.2363E-03 | 1.529E-03 | -1.4672E-03 | 3.1836E-04 |
| 9 | -4.7905 | -1.1394E-01 | 6.1656E-02 | -2.18E-03 | -2.3119E-03 | -3.1168E-04 | 1.2883E-04 | 1.9177E-06 |
| 10 | -1.1026 | -7.018E-02 | 2.4276E-03 | 4.8812E-04 | -8.9448E-04 | 6.0265E-04 | -1.8977E-04 | 2.1897E-05 |
| 11 | 0 | 2.1556E-02 | -2.863E-02 | 8.988E-03 | -1.5677E-03 | 1.729E-04 | -1.5163E-05 | 7.4422E-07 |
| 12 | -1.9556 | 2.153E-02 | -1.5781E-02 | 5.8105E-03 | -9.9084E-04 | 8.9604E-05 | -4.2331E-06 | 8.4029E-08 |
| 13 | -2.4113 | 6.6388E-03 | -8.0344E-03 | 2.6544E-03 | -5.1407E-04 | 5.2412E-05 | -2.6794E-06 | 5.9294E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.432 | mm | 0.0177 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.415 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
