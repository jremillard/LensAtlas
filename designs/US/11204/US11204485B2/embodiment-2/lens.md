# Miniature camera lens, 6 elements, 3.945 mm, f/2

- lens: US11204485B2/embodiment-2
- source: US11204485B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.945
- f_number: 2
- half_field_deg: 37.91
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.945 mm at f/2, with a half field of
37.91 degrees.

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
- Half field: 37.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.381 | air | stop in the patent, stop |
| 2 | 1.588 | 0.471 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 1.825 | 0.07 | air | 2 in the patent, asphere |
| 4 | 1.432 | 0.251 | 1.669 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.331 | 0.187 | air | 4 in the patent, asphere |
| 6 | 4.414 | 0.453 | 1.5462 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 4.253 | 0.024 | air | 6 in the patent, asphere |
| 8 | 3.404 | 0.334 | 1.5697 / 37.71 | 7 in the patent, element 4, asphere |
| 9 | -17.85 | 0.536 | air | 8 in the patent, asphere |
| 10 | 9.994 | 0.305 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -5.039 | 0.879 | air | 10 in the patent, asphere |
| 12 | -3.542 | 0.337 | 1.5464 / 56.04 | 11 in the patent, element 6, asphere |
| 13 | 3.391 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.17 | 13 in the patent |
| 15 | infinity | 0.228 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.67239 | -9.2134E-03 | 2.5285E-02 | -1.4459E-01 | 3.2103E-01 | -3.0422E-01 | 1.6664E-01 | -3.4273E-02 |
| 3 | -19.957 | -7.7173E-02 | 3.7577E-01 | -4.5835E-01 | 5.2998E-01 | -1.3357E-01 | 4.228E-01 | -4.4349E-01 |
| 4 | -5.7272 | -3.8781E-01 | 7.2292E-01 | -6.3322E-01 | 3.0912E-01 | 1.8609E-01 | -3.4341E-02 | -3.0766E-01 |
| 5 | -3.3359 | -1.54E-01 | 4.1651E-01 | -4.7597E-01 | 8.4729E-01 | -1.1932E+00 | 9.2736E-01 | -4.9452E-01 |
| 6 | 10.439 | -2.0164E-02 | -3.2083E-02 | 4.8279E-01 | -1.2175E+00 | 1.4613E+00 | -7.2907E-01 | -4.986E-02 |
| 7 | -163.41 | -4.1661E-01 | 4.6931E-02 | 1.7102E+00 | -3.1776E+00 | 2.4406E+00 | -9.2079E-01 | 1.4539E-01 |
| 8 | -30.259 | -7.2537E-01 | 7.9221E-01 | -1.0675E-01 | 3.9948E-01 | -1.804E+00 | 1.9244E+00 | -6.3531E-01 |
| 9 | -689.39 | -2.5363E-01 | 6.2115E-02 | 3.4019E-01 | -5.4388E-01 | 3.3729E-01 | -1.6402E-02 | -1.9872E-02 |
| 10 | -1248.3 | -3.4742E-02 | -1.321E-01 | -5.5998E-02 | 2.9478E-01 | -3.0709E-01 | 1.3265E-01 | -1.9396E-02 |
| 11 | -35.031 | -8.2322E-02 | -1.2121E-02 | -8.0248E-02 | 1.2815E-01 | -7.5808E-02 | 1.7274E-02 | -7.1987E-04 |
| 12 | 1.6803 | -3.183E-01 | 1.2437E-01 | 3.3355E-03 | -1.4913E-02 | 3.8707E-03 | -5.4271E-04 | -4.8131E-05 |
| 13 | -27.746 | -2.1284E-01 | 1.286E-01 | -5.3715E-02 | 1.521E-02 | -2.7235E-03 | 2.5785E-04 | -9.0073E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.945 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.905 deg | 3.11 | mm | 0.0622 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index for green light (546 to 555 nm), and none fits the d line. For
  example, 1.5187 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
