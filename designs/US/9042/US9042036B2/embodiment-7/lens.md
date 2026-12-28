# Miniature camera lens, 7 elements, 5.15 mm, f/2.2

- lens: US9042036B2/embodiment-7
- source: US9042036B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.2
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 5.15 mm at f/2.2, with a half field
of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.214 | air | stop |
| 2 | 2.57008 | 0.26 | 1.64 / 23.3 | element 1, asphere |
| 3 | 1.98678 | 0.109 | air | asphere |
| 4 | 2.16112 | 0.99 | 1.535 / 56.3 | element 2, asphere |
| 5 | -11.9236 | 0.379 | air | asphere |
| 6 | -4.4597 | 0.372 | 1.64 / 23.3 | element 3, asphere |
| 7 | -351.8649 | 0.32 | air | asphere |
| 8 | 6.3434 | 0.581 | 1.544 / 55.9 | element 4, asphere |
| 9 | -12.2842 | 0.349 | air | asphere |
| 10 | -1.87247 | 0.32 | 1.64 / 23.3 | element 5, asphere |
| 11 | -2.19775 | 0.05 | air | asphere |
| 12 | -96.5726 | 0.534 | 1.535 / 56.3 | element 6, asphere |
| 13 | -2.06768 | 0.301 | air | asphere |
| 14 | -14.9306 | 0.829 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.63016 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.516 / 64.1 |  |
| 17 | infinity | 0.475 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.98315 | 6.28108E-03 | 8.34375E-03 | -5.61055E-03 | 2.84857E-04 | 2.80938E-04 | 0 |
| 3 | -7.441 | 4.042E-03 | 8.02567E-03 | -6.71462E-03 | 2.22911E-03 | -3.6543E-04 | 0 |
| 4 | -4.79409 | -1.98815E-02 | 3.10872E-02 | -3.05136E-02 | 1.12996E-02 | 4.04056E-04 | -1.51237E-03 |
| 5 | -1 | -3.62901E-02 | -7.613E-03 | 6.61852E-03 | -1.00451E-02 | 5.85395E-03 | -1.38569E-03 |
| 6 | -10.5906 | -8.42035E-02 | 4.54276E-02 | -3.0307E-02 | 1.68226E-02 | -5.15313E-03 | 7.32908E-04 |
| 7 | 5 | -6.05532E-02 | 3.34852E-02 | -1.34686E-02 | 3.88702E-03 | -9.82442E-04 | 1.59137E-04 |
| 8 | -1 | -3.31666E-02 | -9.51171E-03 | 3.31767E-03 | -1.20824E-03 | -3.10412E-04 | 1.45176E-04 |
| 9 | -20 | 7.05646E-03 | -2.15858E-02 | 3.33997E-03 | 1.47744E-04 | 1.46196E-05 | -2.35752E-05 |
| 10 | -1.81336 | 1.08256E-01 | -8.36367E-02 | 4.26491E-02 | -1.53846E-02 | 3.5182E-03 | -3.75537E-04 |
| 11 | -2.64084 | 3.64798E-02 | -2.74059E-02 | 1.25566E-02 | -3.97264E-03 | 7.99145E-04 | -6.73076E-05 |
| 12 | -1 | -3.54952E-02 | 1.3591E-02 | -3.01045E-03 | 3.53923E-04 | -2.68548E-06 | -3.0057E-06 |
| 13 | -7.56703 | -7.56976E-03 | 1.70535E-04 | 3.99191E-03 | -1.30996E-03 | 1.6413E-04 | -7.49706E-06 |
| 14 | 4.58213 | -3.08613E-02 | 2.61409E-03 | 3.19026E-05 | 3.18273E-05 | 5.26362E-07 | -4.9072E-07 |
| 15 | -6.57759 | -1.97875E-02 | 2.87199E-03 | -3.63595E-04 | 2.74548E-05 | -1.28243E-06 | 2.72669E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.56 | mm | 0.132 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.06 | mm | 0.0565 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.77 | mm | 0.0622 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.09 | mm | 0.257 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
