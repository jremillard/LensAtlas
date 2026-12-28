# Miniature camera lens, 6 elements, 3.92 mm, f/2.28

- lens: US9671588B2/embodiment-8
- source: US9671588B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.28
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.92 mm at f/2.28, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -66, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 2.105 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.814 | 0.078 | air | asphere |
| 4 | 1.55 | 0.437 | 1.544 / 55.9 | element 2, asphere |
| 5 | 100 | 0.114 | air | asphere |
| 6 | -17.344 | 0.24 | 1.64 / 23.5 | element 3, asphere |
| 7 | 3.634 | 0.228 | air | asphere |
| 8 | 3.479 | 0.422 | 1.544 / 55.9 | element 4, asphere |
| 9 | 5.198 | 0.348 | air | asphere |
| 10 | -39.154 | 1.084 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.235 | 0.05 | air | asphere |
| 12 | 3.049 | 0.457 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.828 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.724 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4899 | -4.5205E-02 | 5.1197E-02 | -4.0943E-02 | -8.6014E-03 | 1.51E-04 | -1.2201E-12 | -2.2709E-13 |
| 3 | -9.8839 | -1.2247E-01 | 6.0345E-02 | -6.6411E-02 | -5.0626E-03 | -7.1739E-04 | 7.0003E-12 | 9.4712E-13 |
| 4 | -6.8085 | -3.2748E-02 | -7.3451E-02 | 1.2284E-03 | -3.0791E-02 | -3.5962E-04 | -8.4906E-04 | -2.7109E-12 |
| 5 | 90 | 4.9659E-02 | -2.4952E-01 | 2.126E-01 | -8.5375E-02 | 3.8509E-04 | 3.1939E-04 | 4.6755E-12 |
| 6 | -90 | 1.379E-01 | -3.3291E-01 | 4.257E-01 | -2.3612E-01 | 4.7718E-02 | 5.3133E-05 | 1.5149E-04 |
| 7 | 6.1144 | 5.382E-02 | -1.0592E-01 | 1.1785E-01 | -5.9685E-02 | 1.1319E-02 | 5.2256E-06 | -2.1479E-05 |
| 8 | -46.73 | -5.4516E-03 | -3.1108E-02 | 6.8351E-03 | 1.7495E-02 | -5.2383E-03 | -2.7941E-06 | -6.5874E-06 |
| 9 | -15.373 | -1.0078E-01 | 3.075E-02 | -1.5314E-02 | -1.4654E-02 | 2.1011E-02 | -5.2369E-03 | -1.056E-05 |
| 10 | 90 | 4.2271E-02 | -1.2529E-01 | 1.3527E-01 | -9.715E-02 | 3.6467E-02 | -5.2777E-03 | -1.6489E-04 |
| 11 | -7.1106 | -2.3773E-02 | -1.9586E-02 | 3.1412E-02 | -9.8738E-03 | 2.4407E-04 | 3.4269E-04 | -4.3067E-05 |
| 12 | 0.49048 | -2.2898E-01 | 6.3251E-02 | 2.0475E-03 | -5.6386E-03 | 1.4705E-03 | -1.6603E-04 | 6.9222E-06 |
| 13 | -4.5643 | -1.1128E-01 | 5.3012E-02 | -1.9274E-02 | 4.7017E-03 | -7.3304E-04 | 6.4713E-05 | -2.4059E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.93 | mm | 0.303 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.79 | mm | 0.142 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  curved image surface.
