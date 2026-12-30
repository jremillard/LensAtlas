# Miniature camera lens, 7 elements, 3.74 mm, f/2.1

- lens: US8599495B1/embodiment-5
- source: US8599495B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.1
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.74 mm at f/2.1, with a
half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 2.03641 | 0.498 | 1.544 / 55.9 | element 1, asphere |
| 3 | -23.5516 | 0.03 | air | asphere |
| 4 | 2.62798 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.62205 | 0.426 | air | asphere |
| 6 | 248.6645 | 0.508 | 1.544 / 55.9 | element 3, asphere |
| 7 | -44.7427 | 0.132 | air | asphere |
| 8 | 4.6253 | 0.365 | 1.544 / 55.9 | element 4, asphere |
| 9 | 24.2818 | 0.241 | air | asphere |
| 10 | -1.59619 | 0.25 | 1.65 / 21.4 | element 5, asphere |
| 11 | -2.35731 | 0.03 | air | asphere |
| 12 | 3.574 | 0.825 | 1.544 / 55.9 | element 6, asphere |
| 13 | -2.06324 | 0.457 | air | asphere |
| 14 | -1.89441 | 0.32 | 1.544 / 55.9 | element 7, asphere |
| 15 | 2.83764 | 0.35 | air | asphere |
| 16 | infinity | 0.145 | 1.517 / 64.2 |  |
| 17 | infinity | 0.204 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 2.20625 | -1.75513E-02 | -3.96576E-02 | 8.70611E-02 | -1.76322E-01 | 1.67677E-01 | -7.01622E-02 |
| 3 | -1 | 3.06838E-02 | 5.61015E-02 | -1.1711E-01 | 9.72894E-02 | -2.38813E-02 | -9.74824E-03 |
| 4 | 0.737774 | -1.27831E-01 | 1.53096E-01 | -1.43188E-01 | -1.49053E-02 | 1.03153E-01 | -5.68855E-02 |
| 5 | -4.6087 | -3.6714E-02 | 9.1477E-02 | -1.02582E-01 | 5.13291E-02 | -1.57919E-02 | 3.40552E-03 |
| 6 | -8.5 | -2.57989E-02 | -1.55297E-02 | 2.26274E-02 | -3.91197E-02 | 1.70202E-02 | 0 |
| 7 | -1 | -1.05499E-01 | 3.32319E-02 | -1.93231E-02 | -7.07693E-03 | 2.21073E-03 | 0 |
| 8 | -12.5015 | -1.38805E-01 | 4.14127E-03 | 1.53781E-02 | -1.01486E-02 | -9.20265E-03 | 4.46565E-03 |
| 9 | -1 | -6.34312E-02 | -4.60031E-02 | 1.1632E-02 | -2.46831E-03 | -8.59666E-04 | 1.7466E-03 |
| 10 | -3.56188 | 2.4211E-01 | -3.21783E-01 | 2.32868E-01 | -1.42663E-01 | 5.87983E-02 | -9.87907E-03 |
| 11 | -13.5942 | 8.14332E-02 | -1.10006E-01 | 6.9119E-02 | -3.64787E-02 | 1.28753E-02 | -1.75963E-03 |
| 12 | -3.39853 | -1.07531E-01 | 4.54702E-02 | -1.84675E-02 | 2.21076E-03 | -2.65924E-04 | 1.12042E-04 |
| 13 | -4.40903 | -1.45461E-02 | -1.61418E-02 | 2.48627E-02 | -1.18993E-02 | 2.54456E-03 | -2.06928E-04 |
| 14 | -2.12503 | -4.53039E-02 | 1.65877E-02 | -8.83767E-04 | -8.66834E-05 | -3.82312E-06 | 1.23641E-06 |
| 15 | -20.0964 | -2.63996E-02 | 6.43803E-03 | -1.44751E-03 | 1.6118E-04 | -1.33173E-05 | 6.78805E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.14 | mm | 0.0571 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 69.73 | mm | 0.558 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.43 | mm | 0.0834 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.74 | mm | 0.0699 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Corrected on 2026-12-30: the radius of surface 2 is 2.03641; the patent prints 2.0341. USRE46711E
  prints the same lens with 2.03641. Only then does the printed focal length 3.74 come out (3.740
  instead of 3.734), and the light spots are less than half as large.
