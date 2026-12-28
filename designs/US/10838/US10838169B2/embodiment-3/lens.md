# Miniature camera lens, 7 elements, 6.257 mm, f/1.6

- lens: US10838169B2/embodiment-3
- source: US10838169B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.257
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.257 mm at
f/1.6, with a half field of 20 degrees.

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
- Half field: 19.9977 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.478 | air | stop |
| 2 | 3.133247792 | 1 | 1.544 / 56.09 | element 1, asphere |
| 3 | -29.18622727 | 0.1 | air | asphere |
| 4 | 13.56514942 | 0.275 | 1.544 / 56.09 | element 2, asphere |
| 5 | 4.500689588 | 0.025 | air | asphere |
| 6 | 3.434531578 | 0.736 | 1.544 / 56.09 | element 3, asphere |
| 7 | 18.15120713 | 0.062 | air | asphere |
| 8 | 10.02043639 | 0.769 | 1.661 / 20.39 | element 4, asphere |
| 9 | 1.846692851 | 0.375 | air | asphere |
| 10 | 3.837222995 | 0.44 | 1.515 / 56.55 | element 5, asphere |
| 11 | 7.053608055 | 0.098 | air | asphere |
| 12 | 2.650594367 | 0.395 | 1.661 / 20.39 | element 6, asphere |
| 13 | 3.789786932 | 1.075 | air | asphere |
| 14 | 5.320360687 | 0.688 | 1.584 / 29.89 | element 7, asphere |
| 15 | 3.447806829 | 0.161 | air | asphere |
| 16 | infinity | 0.175 | 1.517 / 64.2 |  |
| 17 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.9198605 | 4.975445E-04 | -2.191788E-03 | 7.769409E-04 | -3.062781E-04 | 5.865475E-05 | -5.90838E-06 |
| 3 | -16.98626 | 3.731084E-02 | -2.110369E-02 | 4.342392E-03 | -1.722479E-04 | -8.251126E-05 | 9.136346E-06 |
| 4 | 27.427 | 4.23265E-02 | 2.715583E-03 | -1.117654E-02 | 4.273636E-03 | -7.872032E-04 | 6.014973E-05 |
| 5 | -38.61333 | 6.15141E-03 | 8.004535E-02 | -7.862726E-02 | 2.963007E-02 | -5.139265E-03 | 3.415643E-04 |
| 6 | -9.178131 | -2.928505E-05 | 7.293121E-02 | -7.526724E-02 | 2.964403E-02 | -5.202982E-03 | 3.383067E-04 |
| 7 | 57.39133 | -4.560688E-02 | 7.039653E-02 | -4.862859E-02 | 1.571173E-02 | -2.319321E-03 | 1.271967E-04 |
| 8 | -3.487819 | -1.13481E-01 | 1.108751E-01 | -5.797996E-02 | 1.6576E-02 | -2.310717E-03 | 1.277043E-04 |
| 9 | -1.281805 | -7.320248E-02 | 3.192608E-02 | 1.806664E-02 | -2.351583E-02 | 1.02371E-02 | -1.4935E-03 |
| 10 | -0.8249022 | 1.200263E-01 | -1.740717E-01 | 1.402847E-01 | -7.533975E-02 | 2.291316E-02 | -2.846854E-03 |
| 11 | -38.53875 | 1.769711E-01 | -1.70271E-01 | 9.231089E-02 | -2.762462E-02 | 2.386684E-03 | 1.910397E-04 |
| 12 | -7.708254 | -3.459088E-02 | 2.76645E-02 | -4.773417E-02 | 4.352002E-02 | -1.666755E-02 | 2.152559E-03 |
| 13 | -28.96254 | -7.440458E-02 | 6.074074E-02 | -5.319211E-02 | 3.268823E-02 | -8.808329E-03 | 8.180323E-04 |
| 14 | -50.15481 | -7.095834E-02 | -1.71229E-03 | 3.585368E-03 | 6.121757E-04 | -2.825444E-04 | 2.225535E-05 |
| 15 | -26.30334 | -3.553583E-02 | -1.358331E-02 | 6.585718E-03 | -1.131133E-03 | 7.071253E-05 | 3.888315E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2573 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.241 | mm | 0.0419 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.472 | mm | 0.0998 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.626 | mm | 0.061 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.528 | mm | 0.0282 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.575 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.612 | mm | 0.0929 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -19.299 | mm | 0.154 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element4` (calculated -3.55821), `f_element6` (calculated 11.7226): element
  focal lengths are at the 555 nm reference wavelength; indices are d-line values (about 1% for the
  n=1.661 elements).
