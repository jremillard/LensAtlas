# Miniature camera lens, 5 elements, 5.701 mm, f/2.6

- lens: US7710665B2/embodiment-9
- source: US7710665B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.701
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.701 mm at f/2.6, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.592 | 1.4 | 1.583 / 59.5 | element 1, asphere |
| 2 | -6.984 | 0.06 | air | asphere |
| 3 | 49.772 | 1.07 | 1.694 / 53.5 | element 2 |
| 4 | -2.547 | 0.4 | 1.613 / 37 | element 3 |
| 5 | 4.056 | 0.52 | air |  |
| 6 | -6.89 | 1.5 | 1.53 / 55.8 | element 4, asphere |
| 7 | -1.277 | 0.1 | air | asphere |
| 8 | -6.68 | 1.04 | 1.53 / 55.8 | element 5, asphere |
| 9 | 1.85 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.038576 | -2.5813393E-03 | -7.4665209E-04 | 1.7674786E-06 | -8.0524103E-05 | 0 | 0 |
| 2 | 0.72967817 | 6.2734922E-04 | -2.1421181E-04 | 3.1819697E-05 | -5.004282E-05 | 0 | 0 |
| 6 | -7.0984056 | -3.0631358E-03 | -2.536169E-03 | 1.9529769E-03 | 5.0037594E-04 | -1.3588134E-04 | 0 |
| 7 | -4.5495943 | -6.51016E-02 | 2.501146E-02 | -5.6553461E-03 | 7.4189665E-04 | 2.6380166E-05 | 0 |
| 8 | -278.18367 | -3.8866075E-02 | 1.9110807E-03 | 4.5837171E-03 | -1.8574757E-03 | 2.9333257E-04 | -1.618965E-05 |
| 9 | -7.8674957 | -2.7643684E-02 | 5.3197145E-03 | -7.2554463E-04 | 4.7713893E-05 | -1.3241152E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.701 | mm | 0.0228 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- K of surface 9 is printed as "-0.78674957E+0", the exponent is cut off. It must be E+01, as in the
  other examples: real rays then meet within a few micrometers over the whole field.
