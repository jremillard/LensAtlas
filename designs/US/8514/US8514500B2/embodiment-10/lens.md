# Miniature camera lens, 5 elements, 3.96 mm, f/2.55

- lens: US8514500B2/embodiment-10
- source: US8514500B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.55
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.96 mm at f/2.55, with a half field of
35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 1.50401 | 0.549 | 1.544 / 55.9 | element 1, asphere |
| 3 | 18.5008 | 0.183 | air | asphere |
| 4 | -24.05 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.2041 | 0.691 | air | asphere |
| 6 | -1.06954 | 0.484 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.83884 | 0.05 | air | asphere |
| 8 | 3.348 | 0.66 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.13343 | 0.292 | air | asphere |
| 10 | 16.331 | 0.383 | 1.544 / 55.9 | element 5, asphere |
| 11 | -13.8481 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.475 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.854867 | 1.31296E-02 | -2.54746E-02 | -3.11715E-03 | -1.73848E-01 | 2.40769E-01 | -2.21709E-01 | -4.71635E-02 |
| 3 | -1 | -1.06756E-01 | -6.89907E-02 | -2.01285E-02 | -3.7518E-02 | -2.05195E-03 | 5.40724E-02 | -7.00843E-02 |
| 4 | -1 | -5.15852E-02 | 7.63449E-02 | -3.18783E-02 | -8.79952E-02 | 2.35811E-01 | -7.90539E-02 | -9.46752E-03 |
| 5 | -96.0819 | 1.12195E-01 | 4.70086E-02 | 1.22115E-01 | -1.02047E-01 | -9.79744E-02 | 2.90414E-01 | -1.2586E-01 |
| 6 | -4.64904 | -3.62072E-01 | 1.73203E-01 | 1.65155E-01 | 2.33623E-02 | -5.14093E-01 | 6.62399E-01 | -3.28604E-01 |
| 7 | -1.50696 | -2.54688E-02 | -4.3306E-02 | 4.79982E-02 | 7.56747E-02 | -2.24009E-02 | -3.95209E-02 | 1.55128E-02 |
| 8 | -73.5004 | -5.36306E-02 | 3.41901E-02 | -1.19622E-02 | 9.70526E-04 | 2.04974E-04 | -2.46073E-05 | 0 |
| 9 | -7.61578 | -6.85795E-02 | 2.18428E-02 | -6.70308E-03 | 7.84253E-04 | -1.77762E-06 | -5.44589E-06 | 0 |
| 10 | -56.4792 | -1.61651E-02 | -9.60448E-04 | 6.10677E-04 | 1.35131E-05 | -1.04791E-05 | 0 | 0 |
| 11 | -70 | -1.06425E-02 | 4.0835E-03 | -2.99713E-04 | -3.59557E-05 | 2.71672E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.57 | mm | 0.0606 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.52 | mm | 0.0282 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.83 | mm | 0.111 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
