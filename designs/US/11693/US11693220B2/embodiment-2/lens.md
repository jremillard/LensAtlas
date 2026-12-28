# Miniature camera lens, 8 elements, 8.34 mm, f/2.4

- lens: US11693220B2/embodiment-2
- source: US11693220B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.34
- f_number: 2.4
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 8.34 mm at f/2.4, with a half
field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.485 | air | stop in the patent, stop |
| 2 | 3.293 | 0.716 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 15.491 | 0.048 | air | 2 in the patent, asphere |
| 4 | 12.416 | 0.33 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 7.812 | 0.045 | air | 4 in the patent, asphere |
| 6 | 4.057 | 0.751 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 9.723 | 0.504 | air | 6 in the patent, asphere |
| 8 | -5.144 | 0.35 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | -11.781 | 0.498 | air | 8 in the patent, asphere |
| 10 | 4.399 | 0.31 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 4.009 | 0.669 | air | 10 in the patent, asphere |
| 12 | -22.664 | 0.407 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -11.637 | 0.271 | air | 12 in the patent, asphere |
| 14 | -8.526 | 1.198 | 1.661 / 20.53 | 13 in the patent, element 7, asphere |
| 15 | -7.222 | 0.845 | air | 14 in the patent, asphere |
| 16 | -18 | 0.5 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 5.879 | 0.3 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.79 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.031362 | -4.1648E-04 | 1.1126E-04 | 1.4974E-05 | 4.8721E-06 | 1.4544E-06 | 2.7757E-07 | -4.4213E-08 |
| 3 | 54.147 | -1.9566E-03 | 2.1422E-05 | 3.4098E-05 | 1.4251E-05 | 4.4362E-06 | 8.7726E-07 | 1.6449E-07 |
| 4 | -22.133 | -6.0547E-04 | 4.9543E-05 | 5.3057E-05 | 1.6066E-05 | 4.1324E-06 | 1.2226E-06 | 2.4299E-07 |
| 5 | 1.9701 | 6.3201E-04 | -9.8909E-05 | -3.9924E-05 | -2.2343E-06 | 8.8284E-07 | 9.9369E-08 | 2.8752E-07 |
| 6 | 0.81943 | 3.4442E-03 | 2.497E-04 | -3.4273E-06 | -5.7989E-06 | 1.0526E-06 | 9.3185E-08 | -7.6649E-07 |
| 7 | -26.45 | -3.5517E-03 | -6.0078E-04 | 4.3899E-05 | 1.2694E-07 | -1.7059E-05 | -8.4553E-06 | -1.5715E-06 |
| 8 | 4.9795 | -2.1171E-04 | -5.2342E-04 | -2.7395E-06 | -5.3367E-05 | -2.4434E-05 | -3.6312E-06 | 2.1076E-06 |
| 9 | 13.182 | -5.9187E-04 | -7.1525E-04 | -4.0272E-04 | -3.6693E-05 | 5.7951E-06 | 2.7459E-06 | 6.3423E-07 |
| 10 | -11.554 | -2.843E-03 | -7.448E-04 | 8.8858E-05 | 6.6013E-05 | 2.206E-05 | 4.1248E-06 | -5.5407E-06 |
| 11 | -9.2192 | -1.6758E-03 | -5.5664E-04 | 4.6301E-04 | 1.408E-04 | 1.3456E-05 | -2.1801E-06 | 2.1908E-06 |
| 12 | 79.305 | -1.2879E-02 | -4.647E-03 | -4.8646E-04 | -1.5501E-04 | -5.2278E-05 | 3.2317E-06 | 1.1794E-05 |
| 13 | 20.285 | -2.9281E-03 | -3.0695E-03 | -1.0268E-03 | -1.1461E-04 | 2.1574E-05 | 1.3489E-05 | 4.8193E-06 |
| 14 | 16.989 | -8.5472E-03 | -2.8199E-03 | -8.6549E-04 | -6.103E-05 | 3.0449E-06 | 6.8377E-06 | 4.8907E-06 |
| 15 | 3.4937 | -4.7572E-04 | -2.7929E-03 | 1.8116E-04 | 2.2343E-05 | 1.5322E-06 | 7.8697E-08 | -1.327E-08 |
| 16 | 26.986 | -2.2396E-02 | 1.8134E-03 | 2.4558E-05 | 3.8456E-07 | 1.6047E-07 | 8.5545E-09 | -3.2591E-09 |
| 17 | -20.858 | -2.1778E-02 | 1.1054E-03 | -1.7624E-06 | -4.3188E-06 | -2.9951E-07 | 3.5829E-09 | 4.1973E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.34 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.0 deg | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
