# Miniature camera lens, 6 elements, 4.282 mm, f/1.9

- lens: US10914918B2/embodiment-2
- source: US10914918B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.282
- f_number: 1.9
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.282 mm at f/1.9, with a half field of
39.35 degrees.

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
- Half field: 39.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.296 | air | stop in the patent, stop |
| 2 | 1.859 | 0.486 | 1.55 / 38 | 1 in the patent, element 1, asphere |
| 3 | 2.964 | 0.11 | air | 2 in the patent, asphere |
| 4 | 6.012 | 0.406 | 2.1 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 41.603 | 0.054 | air | 4 in the patent, asphere |
| 6 | 6.683 | 0.248 | 1.674 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.874 | 0.269 | air | 6 in the patent, asphere |
| 8 | 10.382 | 0.503 | 1.5 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -15.593 | 0.529 | air | 8 in the patent, asphere |
| 10 | -3.764 | 0.43 | 2.099 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -6.315 | 0.274 | air | 10 in the patent, asphere |
| 12 | 1.061 | 0.657 | 1.533 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 0.97 | 0.58 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.577 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58445 | -3.1430824E-02 | 2.9289728E-02 | -2.1545206E-02 | 9.63125E-03 | -9.101601E-03 | 5.319511E-03 | -1.472521E-03 |
| 3 | 1.4917 | -4.189174E-02 | -6.2530898E-02 | 4.7474039E-02 | 6.15239E-03 | -1.7851176E-02 | 1.044648E-03 | 9.01463E-04 |
| 4 | -2.4273 | 1.2594238E-02 | -4.3473393E-02 | -7.052838E-03 | 4.0231003E-02 | -2.2154717E-02 | 1.319652E-03 | 3.54262E-04 |
| 5 | 1002.8 | -2.607727E-03 | 1.6293408E-02 | -1.2218844E-01 | 7.3829373E-02 | 1.2771055E-02 | -1.5160224E-02 | 1.184448E-03 |
| 6 | 24.305 | -9.3736526E-02 | 8.893338E-03 | -4.5818014E-02 | -3.255635E-02 | 8.8403154E-02 | -3.0811836E-02 | -2.09776E-04 |
| 7 | -14.771 | -2.9322453E-02 | 5.2955585E-02 | -1.0788461E-01 | 1.8716499E-01 | -1.3776744E-01 | 3.222499E-02 | 2.068981E-03 |
| 8 | -159 | -2.3108817E-02 | -4.850966E-03 | 7.1358123E-02 | -5.34699E-02 | 9.51049E-04 | 2.4284246E-02 | -1.1649505E-02 |
| 9 | 89.408 | -2.3067523E-02 | -6.8596037E-02 | 1.2787038E-01 | -9.7405907E-02 | 4.3170407E-02 | -5.920173E-03 | -8.06446E-04 |
| 10 | -9.9288 | 1.1552893E-01 | -2.8007253E-01 | 3.9368805E-01 | -4.391523E-01 | 3.0464835E-01 | -1.1607107E-01 | 1.8142829E-02 |
| 11 | -57.013 | -1.0223399E-01 | 2.0719452E-01 | -2.6240748E-01 | 1.7472695E-01 | -6.5166823E-02 | 1.27E-02 | -9.9E-04 |
| 12 | -5.5925 | -1.0223399E-01 | 2.8928943E-02 | -3.538893E-03 | 3.32967E-05 | 4.57E-05 | 2.71E-06 | -9.83E-07 |
| 13 | -4.1699 | -1.3224885E-01 | 1.7154208E-02 | -2.643167E-03 | 1.8797E-04 | 2.76E-06 | -8.05E-07 | -1.05E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.282 | mm | 0.0171 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
