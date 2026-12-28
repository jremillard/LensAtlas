# Miniature camera lens, 6 elements, 3.648 mm, f/2.05

- lens: US10816773B2/embodiment-3
- source: US10816773B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.648
- f_number: 2.05
- half_field_deg: 38.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.648 mm at f/2.05, with a half field
of 38.47 degrees.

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
- Half field: 38.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.7 | 0.215 | 1.959 / 17.47 | 1 in the patent, element 1, asphere |
| 3 | 1.272 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.317 | 0.572 | 1.545 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 30.486 | 0.163 | air | 4 in the patent, asphere |
| 6 | 2.539 | 0.22 | 1.661 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.657 | 0.379 | air | 6 in the patent, asphere |
| 8 | -3.501 | 0.306 | 1.535 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.235 | 0.377 | air | 8 in the patent, asphere |
| 10 | -0.933 | 0.262 | 1.671 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.162 | 0.035 | air | 10 in the patent, asphere |
| 12 | 2.462 | 1.055 | 1.804 / 46.58 | 11 in the patent, element 6, asphere |
| 13 | 1.678 | 0.77 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.83174 | -1.2048E-01 | 4.6744E-02 | -6.4978E-02 | 2.184E-04 | -6.2755E-03 | 8.1191E-02 | -5.3262E-02 |
| 3 | -2.7648 | -1.473E-01 | 1.3503E-01 | -9.7259E-02 | -1.8033E-01 | 2.0038E-01 | 1.656E-01 | -1.8715E-01 |
| 4 | 0.3886 | -2.4918E-01 | 2.1673E-01 | -1.4902E-01 | -1.7831E-01 | 1.1966E-01 | 2.6696E-01 | -2.6885E-01 |
| 5 | 0 | -1.4206E-01 | 1.6667E-01 | -1.886E-01 | 3.9849E-02 | 5.3431E-02 | -6.0373E-02 | 5.7319E-03 |
| 6 | -5.9643 | -2.0805E-01 | -1.749E-03 | 8.2711E-04 | 3.9905E-02 | -4.5745E-02 | -1.0043E-01 | 1.5765E-01 |
| 7 | -8.3649 | -1.1892E-01 | -8.1555E-02 | 3.9896E-02 | 8.0243E-02 | -1.0051E-01 | -1.0704E-01 | 1.586E-01 |
| 8 | 0 | -1.8858E-01 | -1.1393E-02 | -9.5773E-02 | 4.698E-02 | 5.6876E-02 | -2.1007E-02 | 1.6494E-02 |
| 9 | 2.9298 | -1.2347E-01 | 3.1262E-02 | 2.9996E-02 | -5.9948E-03 | 2.2325E-02 | 4.2047E-02 | -1.7169E-02 |
| 10 | -5.1076 | -4.7825E-02 | -1.1423E-02 | -4.0924E-03 | 1.3597E-02 | -4.6591E-03 | -1.1785E-02 | 4.005E-03 |
| 11 | -3.8811 | 4.4912E-03 | -1.8364E-02 | 5.6952E-03 | 9.4859E-04 | 3.7444E-04 | 2.032E-04 | -1.8862E-04 |
| 12 | -25.109 | -9.2709E-02 | 2.0585E-02 | 2.226E-05 | -2.1438E-04 | -3.8263E-05 | -6.9895E-06 | 1.7876E-06 |
| 13 | -9.7336 | -4.2606E-02 | 9.2373E-03 | -1.5226E-03 | 9.6058E-05 | 1.1412E-06 | 1.3318E-07 | -6.5955E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.648 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.465 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
