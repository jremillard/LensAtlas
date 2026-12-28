# Miniature camera lens, 6 elements, 4.2 mm, f/2.07

- lens: US9405100B2/embodiment-3
- source: US9405100B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.07
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.2 mm at f/2.07, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.217 | air | stop |
| 2 | 2.37 | 0.483 | 1.543 / 56.5 | element 1, asphere |
| 3 | -21.803 | 0.05 | air | asphere |
| 4 | 2.747 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.708 | 0.338 | air | asphere |
| 6 | 8.16 | 0.461 | 1.543 / 56.5 | element 3, asphere |
| 7 | 5.785 | 0.197 | air | asphere |
| 8 | 305.985 | 0.456 | 1.543 / 56.5 | element 4, asphere |
| 9 | -2.31 | 0.386 | air | asphere |
| 10 | -0.914 | 0.285 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.258 | 0.192 | air | asphere |
| 12 | 1.715 | 0.9 | 1.543 / 56.5 | element 6, asphere |
| 13 | 1.431 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.25381 | -4.3261E-04 | 1.0703E-02 | -1.6978E-02 | 7.9623E-05 | 2.8188E-02 | -2.1606E-02 | 0 |
| 3 | -20 | -3.7924E-04 | 6.4702E-02 | -8.8112E-02 | 3.305E-02 | 6.1037E-03 | -1.5862E-02 | 0 |
| 4 | -19.708 | -1.8028E-02 | 2.8578E-02 | -1.8991E-02 | -3.901E-02 | 1.7352E-02 | -8.7443E-03 | 0 |
| 5 | -5.5454 | -3.3774E-02 | 1.8018E-02 | 3.8009E-02 | -9.9688E-02 | 5.4569E-02 | -8.0099E-03 | 0 |
| 6 | 2.859 | -5.5935E-02 | -1.9881E-02 | 1.5339E-02 | 5.633E-03 | -6.2692E-04 | 0 | 0 |
| 7 | -12.693 | -6.6442E-02 | 1.9509E-02 | -4.5863E-02 | 6.6107E-03 | 4.0076E-03 | 0 | 0 |
| 8 | -20 | -7.6005E-02 | -3.8014E-03 | 1.2471E-02 | -2.7696E-02 | -1.1912E-02 | 3.4966E-02 | -1.208E-02 |
| 9 | 1.1076 | -3.054E-02 | -5.8796E-03 | 8.1726E-03 | 1.4417E-02 | 7.0797E-04 | -9.5575E-04 | 0 |
| 10 | -3.7451 | -3.9649E-02 | -1.5555E-02 | 6.4762E-02 | -2.1115E-02 | -4.0215E-03 | 1.2756E-03 | 2.4717E-04 |
| 11 | -0.78937 | 1.0498E-01 | -1.9811E-02 | 8.4971E-03 | 3.4516E-03 | -1.0628E-03 | -7.0899E-04 | 1.871E-04 |
| 12 | -12.153 | -1.1171E-01 | 4.2713E-02 | -2.1124E-02 | 8.939E-03 | -2.0697E-03 | 2.3709E-04 | -1.0734E-05 |
| 13 | -5.8456 | -5.3577E-02 | 1.5409E-02 | -4.5079E-03 | 9.5885E-04 | -1.3318E-04 | 1.0479E-05 | -3.5225E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.65 | mm | 0.0612 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -39.26 | mm | 0.314 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.7 | mm | 0.0616 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 135.54 | mm | 1.08 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 138.128): nearly powerless element; printed 135.54,
  the table gives 138.1.
