# Wide-angle lens, 6 elements, 1.84 mm, f/2.35

- lens: US10649179B2/embodiment-2
- source: US10649179B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.84
- f_number: 2.35
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.84 mm at f/2.35, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.431 | 0.28 | 1.515 / 56.5 | element 1, asphere |
| 2 | 1.949 | 0.359 | air | asphere |
| 3 | 0.959 | 0.28 | 1.621 / 24.4 | element 2, asphere |
| 4 | 0.813 | 0.284 | air | asphere |
| 5 | infinity | 0.014 | air | stop |
| 6 | 6.62 | 0.393 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.743 | 0 | air | asphere |
| 8 | infinity | 0.103 | air |  |
| 9 | 1.71 | 0.57 | 1.544 / 55.9 | element 4, asphere |
| 10 | -1.809 | 0.37 | air | asphere |
| 11 | -0.794 | 0.27 | 1.669 / 19.5 | element 5, asphere |
| 12 | -1.748 | 0.034 | air | asphere |
| 13 | 1.077 | 0.923 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.338 | 0.35 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.446 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -85.869 | 5.001E-01 | -6.1502E-01 | 4.5692E-01 | -2.0411E-01 | 5.0257E-02 | -5.0983E-03 | 0 |
| 2 | -43.64 | 1.2346E+00 | -1.4142E+00 | 4.9472E-01 | 6.3417E-01 | -5.8068E-01 | 1.2791E-01 | 0 |
| 3 | -0.079062 | -2.3787E-01 | 7.2251E-01 | -6.3433E+00 | 1.5928E+01 | -1.9213E+01 | 8.0434E+00 | 0 |
| 4 | -2.0225 | 1.0615E-01 | 2.942E+00 | -2.3577E+01 | 8.5504E+01 | -1.1307E+02 | 0 | 0 |
| 6 | -58.844 | -1.8429E-01 | -1.0165E+00 | 6.9893E+00 | -2.7112E+01 | 3.3441E+01 | 0 | 0 |
| 7 | 0.54188 | -1.257E+00 | 3.5463E+00 | -1.1745E+01 | 2.4423E+01 | -2.6481E+01 | 0 | 0 |
| 9 | -47.466 | 1.6031E-02 | -1.7501E+00 | 7.4623E+00 | -1.4495E+01 | 1.53E+01 | -7.8169E+00 | 0 |
| 10 | -51.817 | -8.8536E-01 | 2.0689E+00 | -6.1164E+00 | 1.233E+01 | -1.1593E+01 | 3.5561E+00 | 0 |
| 11 | -6.2484 | 6.9812E-01 | -4.3916E+00 | 1.0529E+01 | -1.2252E+01 | 7.1449E+00 | -1.8544E+00 | 0 |
| 12 | -3.5885 | 8.6301E-01 | -2.6713E+00 | 4.8803E+00 | -4.8708E+00 | 2.6732E+00 | -7.5737E-01 | 8.6168E-02 |
| 13 | -9.682 | -1.4521E-01 | 6.0843E-02 | -4.867E-02 | 7.0201E-02 | -4.9226E-02 | 1.4829E-02 | -1.6026E-03 |
| 14 | -12.607 | -4.7004E-02 | 3.1913E-02 | -4.2279E-02 | 2.7314E-02 | -9.3555E-03 | 1.6571E-03 | -1.2358E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.00736 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.97 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.78 | mm | 0.262 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -32.4144): meniscus of weak power, printed -32.78 (1%
  off) is within its sensitivity to rounding/index.
