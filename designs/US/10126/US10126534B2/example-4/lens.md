# Wide-angle lens, 10 elements, 2.421 mm, f/2.3

- lens: US10126534B2/example-4
- source: US10126534B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.421
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.421 mm at f/2.3, with a half field of
56 degrees.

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
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5899 | 1.014 | 1.8 / 29.84 | element 1 |
| 2 | 3.43523 | 0.901 | air |  |
| 3 | 22.13665 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.92328 | 2.697 | air | asphere |
| 5 | -10.5576 | 0.676 | 1.59282 / 68.62 | element 3 |
| 6 | 4.4798 | 0.354 | air |  |
| 7 | 5.65265 | 2.254 | 1.883 / 40.76 | element 4 |
| 8 | -8.84809 | 2.335 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 12.32374 | 0.923 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -4.82235 | 0.225 | air | asphere |
| 12 | -8.60787 | 0.563 | 1.804 / 46.58 | element 6 |
| 13 | 4.06367 | 2.159 | 1.497 / 81.54 | element 7 |
| 14 | -4.33714 | 0.225 | air |  |
| 15 | 9.33876 | 1.679 | 1.53112 / 55.3 | element 8, asphere |
| 16 | -4.80008 | 0.225 | air | asphere |
| 17 | -6.2805 | 0.563 | 1.7847 / 26.29 | element 9 |
| 18 | 7.54633 | 2.087 | 1.497 / 81.54 | element 10 |
| 19 | -6.0017 | 3.369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.8080107E-18 | 6.208495E-02 | -2.0852102E-02 | -3.4872424E-03 | 3.2684858E-03 | 1.3933303E-05 | -2.9704765E-04 |
| 4 | -5.8400882 | 1.4355447E-03 | 7.0875828E-02 | -3.309845E-03 | -1.7685507E-02 | 4.7581531E-03 | 3.1368468E-03 | -1.5125208E-03 |
| 10 | 0 | 1.7738518E-17 | -7.1008779E-03 | -1.0008876E-02 | 8.4161945E-03 | -4.1902447E-03 | -1.3764299E-03 | 1.815522E-03 |
| 11 | 0 | 7.0470218E-18 | -7.8087995E-03 | -1.5389961E-03 | -5.1003425E-03 | 4.3172143E-03 | 2.7710593E-03 | -6.6192668E-03 |
| 15 | 0 | -4.7321421E-18 | -4.5983881E-03 | 1.0858647E-03 | 5.0603493E-04 | -2.174928E-03 | 1.3955184E-03 | -1.8376374E-04 |
| 16 | 0 | 1.8928568E-17 | 4.9204708E-04 | -3.1187477E-03 | 6.0074345E-03 | -5.5116607E-03 | 1.7483359E-03 | 4.6890997E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 1.8415046E-05 | 1.4988031E-05 | -2.2280805E-06 |
| 4 | -9.6980978E-05 | 1.1927349E-04 | -1.3417545E-05 |
| 10 | -1.7262444E-03 | 1.2662061E-03 | -4.2174287E-04 |
| 11 | 2.9163806E-03 | 5.5102849E-05 | -2.283605E-04 |
| 15 | -1.679847E-04 | 7.3550751E-05 | -8.8871992E-06 |
| 16 | -5.3821675E-04 | 1.5614444E-04 | -1.6020649E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.421 | mm | 0.00968 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
