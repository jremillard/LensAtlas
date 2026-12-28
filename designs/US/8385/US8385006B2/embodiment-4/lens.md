# Miniature camera lens, 6 elements, 4.46 mm, f/2.6

- lens: US8385006B2/embodiment-4
- source: US8385006B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 2.6
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.46 mm at f/2.6, with a
half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.83491 | 0.57 | 1.544 / 55.9 | element 1, asphere |
| 2 | -23.4882 | -0.049 | air | asphere |
| 3 | infinity | 0.18 | air | stop |
| 4 | -18.6567 | 0.278 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.7578 | 0.259 | air | asphere |
| 6 | 2.3473 | 0.284 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.0748 | 0.47 | air | asphere |
| 8 | -1.58033 | 0.357 | 1.632 / 23.4 | element 4, asphere |
| 9 | -2.24068 | 0.065 | air | asphere |
| 10 | 3.406 | 0.627 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.3472 | 0.2 | air | asphere |
| 12 | 1.59162 | 0.596 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.58829 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.65931 | -9.33154E-03 | -2.82703E-02 | -6.36889E-03 | -2.64375E-02 | 5.55531E-04 | 0 |
| 2 | -1 | -5.99498E-02 | -1.04837E-02 | 9.21343E-03 | -3.54169E-02 | 1.40931E-02 | 0 |
| 4 | 0 | 3.56275E-04 | 1.07852E-01 | -4.23176E-02 | -2.17657E-02 | 3.60678E-02 | 0 |
| 5 | -19.2119 | 2.01891E-02 | 5.59198E-02 | 1.28756E-01 | -2.55367E-01 | 1.43016E-01 | 0 |
| 6 | -1 | -9.76301E-02 | -1.01631E-02 | -2.71467E-02 | 7.9039E-03 | -3.66838E-03 | 0 |
| 7 | -1 | -1.95864E-02 | -5.59234E-02 | 1.2484E-02 | -1.65455E-02 | -6.26253E-04 | 0 |
| 8 | -3.06731 | 2.52984E-02 | 4.11863E-02 | -3.81793E-02 | 2.4577E-02 | -2.34361E-02 | 0 |
| 9 | 0.971501 | -8.07438E-03 | 8.44757E-02 | -3.20353E-02 | 6.6838E-03 | -2.64461E-04 | 0 |
| 10 | -1.76892 | -7.09127E-02 | 2.70982E-03 | 6.68203E-04 | -1.93334E-03 | -2.4356E-04 | 0 |
| 11 | 0 | -5.46082E-02 | 2.7161E-03 | -2.58205E-04 | -1.85881E-04 | 2.15888E-05 | 0 |
| 12 | -7.70613 | -8.39249E-02 | 9.14098E-03 | 5.01978E-04 | -4.07349E-05 | -5.73868E-06 | 0 |
| 13 | -6.69083 | -6.76588E-02 | 9.24683E-03 | -1.51491E-03 | 6.33452E-05 | 1.98123E-05 | -1.50566E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.15 | mm | 0.0252 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.03 | mm | 0.128 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.73 | mm | 0.0858 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 129.21 | mm | 1.03 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 22.48 | mm | 0.18 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
