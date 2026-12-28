# Miniature camera lens, 3 elements, 4.6 mm, f/4.12

- lens: US7486328B2/example-2
- source: US7486328B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 4.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Picture-taking lens, image
pick-up unit and hand-held device". It has 3 elements and 6 aspheric surfaces. The focal length is
4.6 mm at f/4.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.242 | 0.88 | 1.5318 / 56 | element 1, asphere |
| 2 | 2.225 | 0.16 | air | asphere |
| 3 | infinity | 0.77 | air | stop in the patent, stop |
| 4 | -1.048 | 0.97 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.799 | 0.1 | air | 4 in the patent, asphere |
| 6 | -6.598 | 0.92 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 2.518 | 0.4 | air | 6 in the patent, asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.787049 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.39778 | -1.0606E-02 | -1.9175E-02 | 2.7306E-02 | -2.3816E-02 | -2.3855E-03 |
| 2 | 8.12693 | -3.5169E-02 | 2.4396E-01 | -9.711E-01 | 1.5342E+00 | 0 |
| 4 | 0.12011 | -8.2323E-02 | 6.5929E-02 | 1.9905E-01 | -5.2337E-01 | 0 |
| 5 | -2.84738 | -2.2769E-01 | 1.8732E-01 | -9.9226E-02 | 2.7805E-02 | -5.2996E-03 |
| 6 | -50 | 4.7658E-02 | -1.5115E-02 | 2.918E-03 | -3.2491E-04 | 1.271E-05 |
| 7 | -41.6841 | -4.9815E-02 | 1.3458E-02 | -1.9904E-03 | 1.5795E-04 | -7.8031E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.79 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 2.8 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
