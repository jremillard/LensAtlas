# Miniature camera lens, 6 elements, 3.805 mm, f/2.1

- lens: US10613299B2/embodiment-1
- source: US10613299B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2.1
- half_field_deg: 38.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.805 mm at f/2.1, with a half field of
38.22 degrees.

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
- Half field: 38.215 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.563 | 0.24 | 1.7174 / 29.5 | 1 in the patent, element 1, asphere |
| 3 | 1.877 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.816 | 0.618 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -7.971 | 0.67 | air | 4 in the patent, asphere |
| 6 | -5.87 | 0.471 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 12.35 | 0.183 | air | 6 in the patent, asphere |
| 8 | -2.496 | 0.457 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.715 | 0.035 | air | 8 in the patent, asphere |
| 10 | 5.869 | 0.64 | 1.713 / 53.94 | 9 in the patent, element 5, asphere |
| 11 | -4.469 | 0.672 | air | 10 in the patent, asphere |
| 12 | -1.76 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 5.186 | 0.198 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.4519 | -2.874E-03 | -3.3001E-02 | -3.4028E-02 | 4.4825E-02 | 2.9241E-02 | -8.8901E-02 | 4.6695E-02 |
| 3 | -4.5809 | 8.1537E-03 | -3.1276E-02 | -6.9568E-02 | 1.0761E-01 | -3.9288E-02 | -3.2191E-02 | 2.5801E-02 |
| 4 | -2.6526 | 5.4795E-02 | -2.1886E-03 | -3.0417E-02 | 4.0619E-02 | -7.8849E-03 | -7.6315E-03 | 1.8697E-03 |
| 5 | 0 | -2.9942E-02 | 3.0209E-03 | 2.9167E-02 | -3.8322E-02 | 3.3077E-02 | -1.7537E-02 | 1.7208E-03 |
| 6 | 0 | -1.7218E-01 | 1.3952E-02 | 4.4466E-02 | -7.8978E-02 | 8.527E-03 | 6.7044E-02 | -4.148E-02 |
| 7 | 0 | -1.3663E-01 | 4.7887E-02 | -1.3337E-02 | 3.7207E-03 | 2.6525E-03 | -1.3895E-03 | 3.2324E-04 |
| 8 | 1.842 | 5.3736E-02 | -1.6046E-02 | 1.7763E-02 | 1.4048E-03 | -1.7714E-03 | -1.9196E-04 | 3.7853E-04 |
| 9 | -3.1536 | -4.1171E-02 | 1.1126E-02 | 5.7844E-03 | -1.4136E-03 | -1.1411E-04 | 2.8284E-04 | -5.1467E-05 |
| 10 | 0 | -2.0515E-02 | 3.0804E-03 | 3.9185E-04 | -2.2352E-04 | -3.0924E-05 | 6.518E-06 | -6.0869E-07 |
| 11 | 0 | 7.9822E-03 | 2.9117E-03 | 4.5108E-04 | -1.2629E-04 | -4.5253E-05 | -2.0462E-06 | 1.6423E-06 |
| 12 | -3.3266 | -3.2521E-02 | 5.0226E-03 | 6.1246E-04 | -7.3313E-05 | -1.014E-05 | -8.5314E-07 | 5.9809E-07 |
| 13 | 0.98744 | -2.9037E-02 | 2.4421E-03 | -1.9302E-05 | -1.7339E-05 | -2.4496E-06 | 5.3911E-08 | 3.4356E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.215 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
