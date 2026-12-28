# Miniature camera lens, 6 elements, 3.64 mm, f/2.08

- lens: US10330891B2/embodiment-6
- source: US10330891B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.08
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.64 mm at f/2.08, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.993 | 0.4 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.299 | 0.08 | air | asphere |
| 4 | 12.573 | 0.387 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.862 | 0.05 | air | asphere |
| 6 | 5.844 | 0.24 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.041 | 0.442 | air | asphere |
| 8 | 34.452 | 0.346 | 1.583 / 30.2 | element 4, asphere |
| 9 | 88.957 | 0.404 | air | asphere |
| 10 | -96.971 | 0.537 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.264 | 0.161 | air | asphere |
| 12 | -19.641 | 0.58 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.051 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7676 | -2.3303E-02 | -2.1029E-02 | -7.2917E-02 | 4.7624E-02 | -4.7687E-03 | 4.0362E-03 | 0 |
| 3 | 41.365 | -1.4152E-01 | -2.1231E-02 | 1.5744E-01 | -1.9157E-01 | 3.0087E-01 | -2.0278E-01 | 0 |
| 4 | -40.466 | -7.7861E-02 | 3.4944E-02 | 1.9389E-01 | -1.3714E-01 | 1.451E-01 | -1.3147E-01 | 0 |
| 5 | -64.965 | -6.9569E-02 | -3.5328E-02 | 2.3263E-01 | -5.0542E-01 | 5.5354E-01 | -2.4425E-01 | 0 |
| 6 | 4.4826 | -3.9605E-02 | -1.2894E-01 | 2.2839E-01 | -2.6515E-01 | 2.4064E-01 | -9.7955E-02 | 0 |
| 7 | 1.2843 | -1.3279E-01 | 1.2E-01 | -2.121E-01 | 2.9793E-01 | -2.0723E-01 | 6.1362E-02 | 0 |
| 8 | 0.2 | -1.1437E-01 | -1.4765E-01 | 4.2302E-01 | -6.3705E-01 | 4.5648E-01 | -1.2291E-01 | 0 |
| 9 | 20 | -9.3368E-02 | -1.82E-01 | 2.5228E-01 | -1.679E-01 | 1.9713E-02 | 3.0755E-02 | -8.4157E-03 |
| 10 | -1.0001 | 1.5437E-01 | -2.1261E-01 | 1.198E-01 | -4.7933E-02 | 1.0965E-02 | -5.067E-04 | -1.2874E-04 |
| 11 | -6.3148 | 9.2905E-02 | -9.1931E-02 | 5.0231E-03 | 2.1835E-02 | -8.7235E-03 | 1.2469E-03 | -6.0136E-05 |
| 12 | 90 | -1.141E-01 | -7.5689E-02 | 7.5124E-02 | -1.3047E-02 | -2.9724E-03 | 1.1954E-03 | -1.0703E-04 |
| 13 | -6.1361 | -9.3815E-02 | 4.0481E-02 | -1.3111E-02 | 3.0547E-03 | -5.0462E-04 | 5.0175E-05 | -2.1647E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.48 | mm | 0.0438 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.88 | mm | 0.039 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 96.16 | mm | 0.769 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
