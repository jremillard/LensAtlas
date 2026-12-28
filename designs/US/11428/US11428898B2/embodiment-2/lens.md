# Miniature camera lens, 6 elements, 3.316 mm, f/2.05

- lens: US11428898B2/embodiment-2
- source: US11428898B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.316
- f_number: 2.05
- half_field_deg: 44.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.316 mm at f/2.05, with a half field
of 44.34 degrees.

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
- Half field: 44.345 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 2.147 | 0.397 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 67.604 | 0.141 | air | 2 in the patent, asphere |
| 4 | -41.208 | 0.525 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -72.916 | 0.06 | air | 4 in the patent, asphere |
| 6 | 11.918 | 0.21 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 7.801 | 0.274 | air | 6 in the patent, asphere |
| 8 | -3.532 | 0.387 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.914 | 0.157 | air | 8 in the patent, asphere |
| 10 | -0.778 | 0.291 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.126 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.109 | 0.929 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.114 | 1.028 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.9469 | -6.1304E-02 | -4.0868E-02 | 1.0509E-01 | -2.8125E-01 | -3.1162E-01 | 1.3189E+00 | -1.03E+00 |
| 3 | -131.51 | -4.5475E-02 | -6.1469E-03 | -1.424E-01 | 1.5463E-01 | -1.7601E-01 | 1.7904E-01 | -2.0825E-01 |
| 4 | -38.692 | 1.1102E-02 | -5.3787E-02 | 1.8765E-01 | -2.2794E-01 | -9.8422E-01 | 2.3632E+00 | -1.6222E+00 |
| 5 | -100.2 | -6.197E-02 | -7.4525E-02 | -1.9118E-02 | 1.6674E-01 | -3.1015E-01 | 4.6615E-02 | 8.5676E-02 |
| 6 | 62.377 | -1.6284E-01 | -1.2613E-01 | -4.5322E-02 | 1.8182E-01 | 7.1789E-02 | -1.7879E-01 | 8.808E-02 |
| 7 | -3.541 | -5.6363E-02 | -8.7109E-02 | -1.5335E-02 | 4.9841E-02 | 2.9643E-02 | -4.6021E-02 | 3.5691E-02 |
| 8 | -12.057 | -1.0436E-01 | 3.5135E-02 | -2.8253E-03 | -6.1721E-02 | -4.1238E-02 | 7.8173E-02 | -7.9118E-03 |
| 9 | 1.3812 | -1.0108E-01 | 6.3085E-02 | 2.0288E-02 | 1.9441E-03 | 8.0991E-03 | 4.854E-03 | -2.3642E-03 |
| 10 | -5.4553 | -1.0071E-02 | -2.6275E-03 | 1.0629E-02 | -1.168E-03 | -5.8681E-03 | -2.8163E-03 | 1.4112E-03 |
| 11 | -4.0743 | 4.751E-02 | -1.6039E-02 | -2.0731E-03 | 2.0185E-04 | 2.6622E-04 | 8.6768E-05 | 1.75E-05 |
| 12 | -7.4316 | -6.6843E-02 | 1.0243E-02 | 1.2467E-04 | -4.4387E-05 | -6.0263E-06 | -2.3387E-06 | 3.8241E-07 |
| 13 | -4.5346 | -3.6885E-02 | 6.9733E-03 | -9.6631E-04 | 5.6827E-05 | -1.2732E-07 | -4.5271E-08 | -8.0369E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.316 | mm | 0.0133 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.345 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
