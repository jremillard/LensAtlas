# Miniature camera lens, 5 elements, 6.1 mm, f/3

- lens: US9557524B2/embodiment-5
- source: US9557524B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 3
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 6.1 mm at f/3, with a
half field of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.46855 | 0.472 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.99223 | 0.418 | air | asphere |
| 3 | infinity | 0.278 | air | stop |
| 4 | -29.6736 | 1.019 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.47219 | 1.512 | air | asphere |
| 6 | -2.97325 | 1.022 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.16031 | 0.464 | air | asphere |
| 8 | -0.84784 | 0.861 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.85707 | 0.05 | air | asphere |
| 10 | 2.30071 | 1.756 | 1.544 / 55.9 | element 5, asphere |
| 11 | 19.2308 | 1.6 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 1.618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.34034 | -4.54095E-04 | -1.57521E-03 | 1.45892E-03 | 2.91486E-04 | 0 | 0 |
| 2 | 1.91141 | -1.63063E-02 | -2.41103E-02 | 1.91901E-02 | -1.26194E-02 | 0 | 0 |
| 4 | 1 | -2.06813E-02 | -1.15274E-02 | 5.05576E-03 | 4.26E-03 | -1.10194E-04 | 0 |
| 5 | 0.533045 | -1.67467E-02 | -4.02034E-03 | 9.51642E-04 | 2.71012E-04 | -1.15724E-03 | 5.63132E-04 |
| 6 | 0.974708 | -1.0197E-02 | 7.96391E-04 | 7.87207E-05 | 2.10532E-04 | 0 | 0 |
| 7 | -0.148833 | -8.76874E-03 | -1.23942E-03 | 3.3659E-04 | 3.24348E-05 | 0 | 0 |
| 8 | -2.0055 | -4.22901E-02 | 1.017E-02 | -8.12018E-04 | 0 | 0 | 0 |
| 9 | -1.04254 | 1.3204E-02 | -1.05327E-03 | 2.03459E-04 | 5.1621E-06 | -4.31884E-06 | 2.82594E-07 |
| 10 | -7.02968 | -1.56014E-03 | 3.08552E-04 | -1.74111E-04 | 1.9507E-05 | -8.70757E-07 | 0 |
| 11 | -17.0025 | -1.23902E-03 | -2.78032E-04 | -4.18139E-05 | 5.8525E-06 | -2.48019E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.31 | mm | 0.21 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.28 | mm | 0.0822 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.66 | mm | 0.0293 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
