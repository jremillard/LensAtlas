# Wide-angle lens, 6 elements, 4.96 mm

- lens: US11899179B2/embodiment-1
- source: US11899179B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.96
- f_number: not given
- half_field_deg: 77.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.96 mm, with a half
field of 77.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.1251 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 77.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.6561 | 1.502 | 1.54 / 55.6 | element 1, asphere |
| 2 | 4.1606 | 1.6604 | air | asphere |
| 3 | 4.6336 | 0.9265 | 1.65 / 23.5 | element 2, asphere |
| 4 | 6.3178 | 1.0815 | air | asphere |
| 5 | 15.148 | 2.5226 | 1.55 / 56.1 | element 3, asphere |
| 6 | -5.5787 | 0.3109 | air | asphere |
| 7 | 12.8553 | 2.65 | 1.6 / 61.5 | element 4, asphere |
| 8 | -5.501 | 0.05 | air | asphere |
| 9 | -7.8586 | 0.9465 | 1.67 / 20.3 | element 5, asphere |
| 10 | 14.0723 | 0.9809 | air | asphere |
| 11 | 4.5729 | 2.816 | 1.54 / 55.6 | element 6, asphere |
| 12 | 5.886 | 1.4705 | air | asphere |
| 13 | infinity | 0.3 | 1.52 / 64.2 |  |
| 14 | infinity | 1.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -68.4083 | 1.7627E-03 | -9.0644E-05 | 3.5165E-06 | -9.0132E-08 | 1.4337E-09 | -1.2773E-11 | 4.858E-14 |
| 2 | -0.9946 | 8.1412E-03 | -1.9946E-03 | 6.4585E-04 | -1.3181E-04 | 1.6069E-05 | -1.0205E-06 | 2.5169E-08 |
| 3 | 0.6968 | 1.76E-03 | -4.6687E-04 | 9.466E-04 | -4.517E-04 | 1.2086E-04 | -1.6698E-05 | 8.5005E-07 |
| 4 | -0.1843 | 1.1632E-02 | 2.4285E-03 | -8.859E-04 | 7.9161E-04 | -2.739E-04 | 4.9264E-05 | -4.1661E-06 |
| 5 | 18.4619 | 1.9177E-03 | 4.9773E-03 | -7.9627E-03 | 8.1292E-03 | -4.6122E-03 | 1.3696E-03 | -1.6596E-04 |
| 6 | -0.2363 | -1.0095E-02 | 4.1763E-03 | -7.6622E-04 | -2.6665E-06 | 3.1182E-05 | -5.249E-06 | 2.9934E-07 |
| 7 | 3.1684 | -1.0993E-02 | 4.0573E-03 | -8.6088E-04 | 1.1678E-04 | -9.7971E-06 | 4.6345E-07 | -9.4976E-09 |
| 8 | -0.6887 | -9.2625E-03 | 1.0127E-03 | 3.6924E-04 | -1.2373E-04 | 1.5009E-05 | -8.4477E-07 | 1.8419E-08 |
| 9 | -8.9311 | -3.6922E-03 | -2.9472E-04 | 4.0947E-04 | -1.1635E-04 | 1.3627E-05 | -7.6133E-07 | 1.7037E-08 |
| 10 | 7.7527 | -2.6639E-03 | 8.4083E-04 | -1.6759E-04 | 1.6617E-05 | -9.0559E-07 | 2.6091E-08 | -3.1352E-10 |
| 11 | -0.6588 | -1.4028E-02 | 1.2744E-03 | -9.8329E-05 | 5.1154E-06 | -1.5882E-07 | 2.6266E-09 | -1.7766E-11 |
| 12 | -0.547 | -6.9456E-03 | 3.6444E-04 | -1.6159E-05 | 4.455E-07 | -8.0331E-09 | 9.7327E-11 | -6.4787E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 4.932 mm and the patent prints 4.96. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
