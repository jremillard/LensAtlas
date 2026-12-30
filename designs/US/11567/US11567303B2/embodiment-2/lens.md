# Miniature camera lens, 5 elements, 6.735 mm, f/2.42

- lens: US11567303B2/embodiment-2
- source: US11567303B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.735
- f_number: 2.42
- half_field_deg: 18.33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.735 mm at f/2.42, with a half
field of 18.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.617 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.854 | 0.872 | 1.6461 / 34.05 | element 1, asphere |
| 2 | -8.521 | 0.078 | air | asphere |
| 3 | -14.001 | 0.24 | 1.661 / 20.53 | element 2, asphere |
| 4 | 1.989 | 0.201 | air | asphere |
| 5 | 2.937 | 1.183 | 1.5806 / 60.08 | element 3, asphere |
| 6 | 3.593 | 0.367 | air | asphere |
| 7 | -19.724 | 1.05 | 1.661 / 20.53 | element 4, asphere |
| 8 | 6.72 | 0.285 | air | asphere |
| 9 | -32.271 | 1 | 1.661 / 20.53 | element 5, asphere |
| 10 | -11.494 | 0.167 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.823 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.045974 | -4.4437E-03 | 1.8917E-03 | -5.4304E-03 | 3.3763E-03 | -8.1498E-04 | -3.5208E-04 | 1.4638E-04 |
| 2 | 33.914 | 2.7011E-02 | -4.9805E-03 | 5.5952E-03 | -1.3759E-03 | 5.7683E-04 | -7.8531E-04 | 3.5484E-04 |
| 3 | 102.45 | 1.775E-02 | 7.4476E-03 | 3.2493E-03 | -1.7108E-03 | -2.4098E-04 | -8.6933E-05 | 1.9623E-04 |
| 4 | 1.5338 | -2.7789E-02 | 6.5066E-03 | 9.4963E-03 | -8.5623E-03 | 1.3439E-03 | 3.6233E-03 | -3.8395E-03 |
| 5 | -3.2525 | -1.6413E-03 | 8.2229E-03 | -7.6721E-03 | 1.6773E-02 | -3.177E-04 | -7.9134E-03 | 3.6238E-03 |
| 6 | -1.6199 | -4.9217E-02 | 9.1553E-04 | -3.0511E-02 | 9.3117E-03 | 6.9123E-03 | -1.9242E-02 | 4.668E-03 |
| 7 | -0.095934 | -1.6489E-02 | -3.3336E-02 | -7.917E-03 | -1.151E-03 | -6.8932E-03 | -1.0364E-02 | 0 |
| 8 | -60.485 | -4.1095E-02 | 2.0555E-02 | 8.2542E-04 | -5.9976E-04 | -2.8105E-04 | 2.5816E-04 | -8.2057E-05 |
| 9 | 412.34 | -9.4366E-02 | 2.599E-02 | 7.2635E-03 | -8.7413E-04 | -4.1134E-04 | 2.5568E-05 | -5.5175E-06 |
| 10 | 8.7968 | -7.0158E-02 | 1.0701E-02 | -6.4388E-04 | -7.5566E-05 | -3.7317E-05 | 2.1424E-05 | -2.8863E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.735 | mm | 0.0269 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
