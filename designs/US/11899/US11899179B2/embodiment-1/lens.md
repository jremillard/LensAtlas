# Wide-angle lens, 6 elements, 4.96 mm, f/2.99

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
- f_number: 2.99
- half_field_deg: 77.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.96 mm at f/2.99, with a
half field of 77.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.1251 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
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
| 1 | -68.4083 | 0.0017627 | -9.0644e-05 | 3.5165e-06 | -9.0132e-08 | 1.4337e-09 | -1.2773e-11 | 4.858e-14 |
| 2 | -0.9946 | 0.0081412 | -0.0019946 | 0.00064585 | -0.00013181 | 1.6069e-05 | -1.0205e-06 | 2.5169e-08 |
| 3 | 0.6968 | 0.00176 | -0.00046687 | 0.0009466 | -0.0004517 | 0.00012086 | -1.6698e-05 | 8.5005e-07 |
| 4 | -0.1843 | 0.011632 | 0.0024285 | -0.0008859 | 0.00079161 | -0.0002739 | 4.9264e-05 | -4.1661e-06 |
| 5 | 18.4619 | 0.0019177 | 0.0049773 | -0.0079627 | 0.0081292 | -0.0046122 | 0.0013696 | -0.00016596 |
| 6 | -0.2363 | -0.010095 | 0.0041763 | -0.00076622 | -2.6665e-06 | 3.1182e-05 | -5.249e-06 | 2.9934e-07 |
| 7 | 3.1684 | -0.010993 | 0.0040573 | -0.00086088 | 0.00011678 | -9.7971e-06 | 4.6345e-07 | -9.4976e-09 |
| 8 | -0.6887 | -0.0092625 | 0.0010127 | 0.00036924 | -0.00012373 | 1.5009e-05 | -8.4477e-07 | 1.8419e-08 |
| 9 | -8.9311 | -0.0036922 | -0.00029472 | 0.00040947 | -0.00011635 | 1.3627e-05 | -7.6133e-07 | 1.7037e-08 |
| 10 | 7.7527 | -0.0026639 | 0.00084083 | -0.00016759 | 1.6617e-05 | -9.0559e-07 | 2.6091e-08 | -3.1352e-10 |
| 11 | -0.6588 | -0.014028 | 0.0012744 | -9.8329e-05 | 5.1154e-06 | -1.5882e-07 | 2.6266e-09 | -1.7766e-11 |
| 12 | -0.547 | -0.0069456 | 0.00036444 | -1.6159e-05 | 4.455e-07 | -8.0331e-09 | 9.7327e-11 | -6.4787e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.033 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 4.932 mm and the patent prints 4.96. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
