# Miniature camera lens, 5 elements, 4.04 mm, f/2.2

- lens: US9874720B2/embodiment-9
- source: US9874720B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.04 mm at f/2.2, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.327 | air | stop |
| 2 | 1.452 | 0.515 | 1.535 / 55.7 | element 1, asphere |
| 3 | 11.605 | 0.054 | air | asphere |
| 4 | 9.56 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.391 | 0.339 | air | asphere |
| 6 | 7.86 | 0.26 | 1.607 / 26.6 | element 3, asphere |
| 7 | 8.97 | 0.424 | air | asphere |
| 8 | 2.422 | 0.332 | 1.583 / 30.2 | element 4, asphere |
| 9 | 2.454 | 0.555 | air | asphere |
| 10 | 1.567 | 0.762 | 1.514 / 56.8 | element 5, asphere |
| 11 | 1.421 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.1911 | 1.2148E-01 | 3.8839E-02 | -1.9616E-01 | 2.956E-01 | -1.5274E-01 | 2.4472E-03 | -3.0268E-03 |
| 3 | 90 | -1.9127E-01 | 4.0471E-01 | -3.3644E-01 | 6.0338E-02 | 1.4423E-02 | 7.4058E-03 | -1.6242E-02 |
| 4 | 15.426 | -2.6066E-01 | 7.0067E-01 | -7.804E-01 | 5.3976E-01 | -5.0192E-01 | 4.3887E-01 | -1.531E-01 |
| 5 | -14.164 | -1.4643E-03 | 4.6136E-01 | -1.2949E+00 | 3.325E+00 | -5.6068E+00 | 5.0607E+00 | -1.8012E+00 |
| 6 | 22.746 | -2.6357E-01 | 4.6096E-01 | -1.792E+00 | 4.6139E+00 | -6.8958E+00 | 5.5061E+00 | -1.7519E+00 |
| 7 | -89.68 | -2.7532E-01 | 5.2607E-01 | -1.5836E+00 | 2.9676E+00 | -3.2121E+00 | 1.8714E+00 | -4.2724E-01 |
| 8 | -56.522 | 7.6743E-02 | -1.6757E-01 | 1.6565E-01 | -1.6726E-01 | 9.989E-02 | -3.0189E-02 | 3.7226E-03 |
| 9 | -56.903 | -4.5528E-02 | 1.1855E-01 | -1.5783E-01 | 9.385E-02 | -2.9134E-02 | 4.6521E-03 | -3.1116E-04 |
| 10 | -9.317 | -9.195E-02 | 3.8924E-03 | 1.1789E-02 | -4.2375E-03 | 6.8265E-04 | -5.5525E-05 | 1.8696E-06 |
| 11 | -5.4248 | -5.9617E-02 | 1.3412E-02 | -3.2822E-03 | 5.2692E-04 | -4.2249E-05 | 7.1991E-07 | 8.4716E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0162 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 96.01 | mm | 0.768 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 65.97 | mm | 0.528 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 38.44 | mm | 0.308 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
