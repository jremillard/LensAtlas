# Miniature camera lens, 3 elements, 1.06 mm, f/1.5

- lens: US12541079B2/embodiment-9
- source: US12541079B2
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.06
- f_number: 1.5
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.06 mm at f/1.5, with a half field of 31.8 degrees.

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
- Half field: 31.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.005 | air | stop |
| 2 | 1.284 | 0.239 | 1.741 / 27.8 | element 1, asphere |
| 3 | -1.4665 | 0.125 | air | asphere |
| 4 | -0.3023 | 0.163 | 1.686 / 18.4 | element 2, asphere |
| 5 | -0.3834 | 0.03 | air | asphere |
| 6 | 1.3668 | 0.194 | 1.697 / 16.3 | element 3, asphere |
| 7 | 1.7425 | 0.085 | air | asphere |
| 8 | infinity | 0.15 | 1.517 / 64.2 |  |
| 9 | infinity | 0.591 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.03478 | 5.656424E+00 | -2.3359252E+02 | 3.9003831E+03 | -2.2419488E+04 | -2.7056704E+05 | 5.4815078E+06 | -3.8146758E+07 |
| 3 | 1.22366 | 9.5698901E+00 | -4.1659217E+02 | 9.1005994E+03 | -1.1815637E+05 | 8.8186801E+05 | -3.3298987E+06 | 3.1716701E+06 |
| 4 | -3.15757 | 1.1579432E+01 | -2.6736572E+02 | 4.1694856E+03 | -4.4700838E+04 | 3.5364634E+05 | -1.8943629E+06 | 6.1781923E+06 |
| 5 | -2.16634 | 3.5833422E+01 | -9.9113849E+02 | 1.7577692E+04 | -2.0641587E+05 | 1.6072497E+06 | -8.0843477E+06 | 2.4984746E+07 |
| 6 | -2.30532 | 2.6908721E+01 | -8.1132627E+02 | 1.4539675E+04 | -1.6987533E+05 | 1.3032408E+06 | -6.5299126E+06 | 2.0663961E+07 |
| 7 | -2.70719 | 3.7215202E+00 | -3.981544E+01 | 2.1617827E+02 | -9.9488929E+02 | 4.5544527E+03 | -2.2778001E+04 | 7.816531E+04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2308706E+08 | -1.5315108E+08 |
| 3 | 1.4895768E+07 | -3.3155415E+07 |
| 4 | -1.0972006E+07 | 8.1439933E+06 |
| 5 | -4.2933677E+07 | 3.1337243E+07 |
| 6 | -3.7823159E+07 | 3.0716561E+07 |
| 7 | -1.3223727E+05 | 8.3159108E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.96 | mm | 0.00768 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.43 | mm | 0.0914 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.5 | mm | 0.06 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
