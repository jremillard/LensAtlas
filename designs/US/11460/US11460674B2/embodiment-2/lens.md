# Miniature camera lens, 5 elements, 3.52 mm, f/1.65

- lens: US11460674B2/embodiment-2
- source: US11460674B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 1.65
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.52 mm at f/1.65, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.42 | air | stop in the patent, stop |
| 2 | 1.377 | 0.693 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.811 | 0.06 | air | 2 in the patent, asphere |
| 4 | -36.371 | 0.214 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 6.545 | 0.356 | air | 4 in the patent, asphere |
| 6 | -7.987 | 0.236 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | -12.949 | 0.348 | air | 6 in the patent, asphere |
| 8 | -8.818 | 0.742 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.213 | 0.361 | air | 8 in the patent, asphere |
| 10 | -15.685 | 0.304 | 1.5236 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 1.226 | 0.374 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.39 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.41208 | -4.1474E-02 | 1.7256E-01 | -6.4743E-01 | 1.3454E+00 | -1.7004E+00 | 1.1832E+00 | -3.5892E-01 |
| 3 | -16.153 | -5.9432E-02 | 1.2613E-01 | -3.1644E-01 | 7.9093E-01 | -1.2286E+00 | 8.9722E-01 | -2.473E-01 |
| 4 | 89.93 | -3.1206E-02 | 1.8335E-01 | -1.8693E-01 | 9.6825E-02 | -1.6446E-02 | -4.3045E-02 | 5.973E-02 |
| 5 | 32.206 | 3.7595E-02 | 1.3124E-01 | -5.4551E-01 | 2.3458E+00 | -5.2763E+00 | 5.7496E+00 | -2.3361E+00 |
| 6 | 83.112 | -1.6608E-01 | -1.2559E-01 | 3.276E-02 | 3.9514E-01 | -9.0785E-01 | 3.9597E-01 | 2.7843E-01 |
| 7 | -90.002 | -1.1907E-01 | -2.402E-01 | 7.0714E-01 | -1.4875E+00 | 1.9477E+00 | -1.432E+00 | 4.7871E-01 |
| 8 | -90.006 | 1.3209E-02 | -1.1855E-01 | 1.9185E-01 | -1.7577E-01 | 9.9004E-02 | -3.55E-02 | 5.8552E-03 |
| 9 | -0.82337 | 1.6761E-01 | -1.9139E-01 | 1.7512E-01 | -5.4664E-02 | -5.417E-03 | 5.8834E-03 | -8.3621E-04 |
| 10 | 43.98 | -3.1333E-01 | 2.2719E-01 | -8.7178E-02 | 2.1916E-02 | -3.6018E-03 | 3.4863E-04 | -1.4854E-05 |
| 11 | -7.4901 | -1.7142E-01 | 1.2004E-01 | -5.7027E-02 | 1.7253E-02 | -3.2341E-03 | 3.3562E-04 | -1.4443E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.1 deg | 2.95 | mm | 0.059 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
