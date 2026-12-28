# Miniature camera lens, 6 elements, 3.626 mm, f/2.05

- lens: US11156804B2/embodiment-2
- source: US11156804B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.626
- f_number: 2.05
- half_field_deg: 38.62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −+++−− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.626 mm at f/2.05, with a half field of 38.62 degrees.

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
- Half field: 38.62 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.623 | 0.22 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.167 | 0.064 | air | 2 in the patent, asphere |
| 4 | 1.82 | 0.249 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 3.632 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.196 | 0.489 | 1.595 / 67.736 | 5 in the patent, element 3, asphere |
| 7 | -50.272 | 0.707 | air | 6 in the patent, asphere |
| 8 | -6.855 | 0.372 | 1.545 / 55.987 | 7 in the patent, element 4, asphere |
| 9 | -2.898 | 0.321 | air | 8 in the patent, asphere |
| 10 | -0.809 | 0.234 | 1.636 / 23.972 | 9 in the patent, element 5, asphere |
| 11 | -1.071 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.319 | 0.919 | 1.755 / 52.321 | 11 in the patent, element 6, asphere |
| 13 | 1.587 | 0.757 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.9124 | -1.4302E-01 | 1.7808E-01 | -2.3805E-01 | 1.6258E-01 | 8.9484E-02 | -1.6055E-01 | 5.706E-02 |
| 3 | -3.1854 | -1.9108E-01 | 2.2261E-01 | -1.2914E-01 | -2.459E-01 | 2.2844E-01 | 4.5521E-01 | -3.7901E-01 |
| 4 | 1.6476 | -1.5416E-01 | 2.5359E-01 | -1.8301E-01 | -4.3226E-01 | 1.5266E-01 | 7.2282E-01 | -5.1837E-01 |
| 5 | 0 | 6.2604E-02 | 2.4834E-01 | -3.5462E-01 | 4.6243E-02 | 2.5125E-02 | 0 | 0 |
| 6 | 2.992 | -1.8799E-02 | -2.8246E-02 | -4.0581E-02 | -6.7359E-02 | 7.1519E-02 | 3.5145E-02 | -1.1609E-01 |
| 7 | 0 | -7.2408E-02 | 2.5183E-02 | -1.7889E-01 | 1.4875E-01 | -3.7095E-03 | -6.5587E-02 | 0 |
| 8 | 0 | -9.8799E-02 | -7.3664E-03 | -7.5548E-02 | 6.8167E-03 | 2.5466E-02 | -6.4045E-02 | 5.2496E-02 |
| 9 | 4.5963 | -4.9471E-02 | 3.3299E-02 | 1.0017E-02 | -2.3284E-02 | 6.7225E-03 | 1.0754E-02 | -1.1479E-03 |
| 10 | -4.4775 | -5.7175E-02 | 2.2698E-02 | -3.6474E-02 | 1.2397E-02 | 1.089E-02 | -9.147E-03 | 4.8998E-04 |
| 11 | -4.351 | 2.018E-05 | -3.1099E-02 | 6.5546E-03 | 1.5479E-03 | 1.1321E-03 | 5.5216E-04 | -1.9146E-04 |
| 12 | -25.311 | -1.0861E-01 | 1.5375E-02 | 7.3689E-04 | 2.4936E-04 | -3.4917E-05 | -2.7054E-05 | 4.0825E-06 |
| 13 | -8.9464 | -4.7545E-02 | 9.6727E-03 | -1.6476E-03 | 1.1977E-04 | -1.287E-06 | -3.6749E-07 | 6.1914E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.626 | mm | 0.0145 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.62 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
