# Wide-angle lens, 10 elements, 2.436 mm, f/2.31

- lens: US10126534B2/example-2
- source: US10126534B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.436
- f_number: 2.31
- half_field_deg: 55.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.436 mm at f/2.31, with a half field
of 55.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.22774 | 1.014 | 1.85896 / 22.73 | element 1 |
| 2 | 3.43523 | 1.299 | air |  |
| 3 | 56.33933 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.68222 | 2.681 | air | asphere |
| 5 | -8.65462 | 1.014 | 1.59282 / 68.62 | element 3 |
| 6 | 4.53857 | 0.198 | air |  |
| 7 | 5.34112 | 2.253 | 1.883 / 40.76 | element 4 |
| 8 | -7.2946 | 2.065 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 11.65462 | 0.944 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -5.03343 | 0.225 | air | asphere |
| 12 | -7.69182 | 0.563 | 1.804 / 46.58 | element 6 |
| 13 | 4.08659 | 1.942 | 1.497 / 81.54 | element 7 |
| 14 | -5.33616 | 0.225 | air |  |
| 15 | 7.24245 | 1.93 | 1.53112 / 55.3 | element 8, asphere |
| 16 | -3.95944 | 0.225 | air | asphere |
| 17 | -5.93963 | 0.563 | 1.80518 / 25.42 | element 9 |
| 18 | 5.2762 | 2.631 | 1.497 / 81.54 | element 10 |
| 19 | -5.17653 | 3.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.4076414E-17 | 6.8384507E-02 | -2.4756423E-02 | -3.8784148E-03 | 3.9267631E-03 | -6.0952071E-05 | -3.495765E-04 |
| 4 | -6.1426999 | 1.7898935E-03 | 7.9231683E-02 | 2.8191193E-04 | -2.3739399E-02 | 5.757235E-03 | 4.2939468E-03 | -1.8832211E-03 |
| 10 | 0 | 6.3958602E-18 | -8.234364E-03 | -4.2078871E-03 | 2.6042175E-03 | -4.8755531E-03 | 2.5007783E-03 | 1.5703911E-03 |
| 11 | 0 | 3.8748695E-17 | -1.0535719E-02 | 4.8814594E-04 | -4.3441051E-03 | 1.1291648E-03 | 4.3972373E-03 | -5.3191929E-03 |
| 15 | 0 | 0 | -5.0209177E-03 | 3.7504038E-04 | 1.0393155E-03 | -1.972511E-03 | 1.2339111E-03 | -1.984684E-04 |
| 16 | 0 | 8.5311857E-18 | 2.3305948E-03 | -2.9368184E-03 | 5.5596199E-03 | -5.0791019E-03 | 1.7373426E-03 | 3.7868812E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 2.9048234E-05 | 1.6524702E-05 | -2.6071062E-06 |
| 4 | -1.6475827E-04 | 1.4435406E-04 | -1.3417545E-05 |
| 10 | -2.8839115E-03 | 1.3431348E-03 | -2.629706E-04 |
| 11 | 2.0109729E-03 | -9.1331624E-05 | -9.2125259E-05 |
| 15 | -1.4303224E-04 | 7.3743649E-05 | -1.0321926E-05 |
| 16 | -5.1821108E-04 | 1.6175624E-04 | -1.7709856E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.436 | mm | 0.00974 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
