# Wide-angle lens, 7 elements, 6.154 mm, f/1.4

- lens: US11567299B2/embodiment-2
- source: US11567299B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.154
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical image capturing system". It has 7 elements and 14
aspheric surfaces. The focal length is 6.154 mm at f/1.4, with a half field of 50 degrees.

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
- Half field: 49.9999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.334 | air | stop |
| 2 | 6.450400783 | 0.47 | 2.001 / 29.13 | element 1, asphere |
| 3 | -62.83852368 | 0.05 | air | asphere |
| 4 | -300.1979324 | 0.2 | 1.583 / 30.2 | element 2, asphere |
| 5 | 4.562688048 | 0.583 | air | asphere |
| 6 | 21.7287835 | 1.636 | 1.565 / 58 | element 3, asphere |
| 7 | -5.917507151 | 0.05 | air | asphere |
| 8 | -19.78096616 | 0.799 | 1.661 / 20.4 | element 4, asphere |
| 9 | 257.5088701 | 0.967 | air | asphere |
| 10 | -2.918494618 | 1.351 | 1.565 / 58 | element 5, asphere |
| 11 | -1.84078898 | 0.05 | air | asphere |
| 12 | -3.046498613 | 0.694 | 1.565 / 54.5 | element 6, asphere |
| 13 | -3.136061902 | 0.05 | air | asphere |
| 14 | 3.413448149 | 1.055 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.905237308 | 1.4 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.008592067 | -1.804998E-03 | 7.720162E-04 | -2.72638E-04 | 1.950868E-05 |
| 3 | -50 | 1.315829E-02 | -3.415541E-03 | 3.881414E-04 | -1.361557E-05 |
| 4 | -50 | 1.725199E-02 | -6.925912E-03 | 1.319779E-03 | -8.588894E-05 |
| 5 | -2.621055 | -5.775971E-03 | 4.727184E-06 | 1.256034E-04 | -2.250497E-05 |
| 6 | -0.410225 | -1.572264E-03 | -3.560335E-04 | -1.989598E-05 | -1.431487E-05 |
| 7 | 0.5682361 | -8.810532E-03 | 5.998256E-04 | -8.776895E-05 | 1.224441E-06 |
| 8 | 16.56907 | -1.084299E-02 | -3.954749E-05 | -6.774485E-05 | 1.028965E-05 |
| 9 | -50 | -1.958976E-03 | -6.72822E-04 | 6.518929E-05 | -6.32408E-07 |
| 10 | -3.037213 | -8.201802E-03 | 4.852005E-04 | 7.751649E-05 | -4.188113E-06 |
| 11 | -3.071622 | -5.682403E-03 | 2.310304E-04 | 1.594305E-06 | 3.553474E-07 |
| 12 | -6.686955 | 3.702756E-03 | -1.138177E-04 | -8.65184E-06 | 3.04567E-07 |
| 13 | -2.126259 | 4.95329E-04 | 1.796575E-04 | -3.947078E-06 | -9.55959E-08 |
| 14 | -5.568998 | -3.260494E-03 | -6.174505E-05 | 6.604382E-06 | -1.448456E-07 |
| 15 | -3.771665 | -3.329339E-03 | 9.267181E-05 | -1.601549E-06 | 6.192544E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1538 | mm | 0.0246 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.828 | mm | 0.0466 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.661 | mm | 0.0613 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.385 | mm | 0.0671 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.518 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.051 | mm | 0.0484 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 104.296 | mm | 0.834 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.981 | mm | 0.0718 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -27.7592): printed -27.518 vs -27.759 from the data;
  matches n about 1.667 instead of the printed 1.661.
