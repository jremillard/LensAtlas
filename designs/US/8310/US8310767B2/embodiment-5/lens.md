# Miniature camera lens, 6 elements, 2.99 mm, f/2.9

- lens: US8310767B2/embodiment-5
- source: US8310767B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.9
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.99 mm at f/2.9, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.678652 | 0.466 | 1.544 / 55.9 | element 1, asphere |
| 2 | 30.001695 | 0.05 | air | asphere |
| 3 | 7.007736 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 4 | 2.998757 | 0.05 | air | asphere |
| 5 | infinity | 0.039 | air | stop |
| 6 | 3.506372 | 0.318 | 1.614 / 25.6 | element 3, asphere |
| 7 | 4.95341 | 0.208 | air | asphere |
| 8 | 9.955567 | 0.26 | 1.514 / 56.8 | element 4, asphere |
| 9 | 3.072983 | 0.153 | air | asphere |
| 10 | -4.077037 | 0.644 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.620079 | 0.107 | air | asphere |
| 12 | -8.337085 | 0.362 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.836973 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.475 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -20.0089 | 3.80108E-01 | -8.1496E-01 | 9.6601E-01 | -6.25729E-02 | -1.37423E+00 | 1.00185E+00 |
| 2 | -1 | -3.57333E-01 | 1.14385E+00 | -2.26356E+00 | 2.9344E+00 | -4.17981E+00 | 3.60537E+00 |
| 3 | 44.6964 | -3.55427E-01 | 1.53453E+00 | -2.05244E+00 | -2.02999E+00 | 1.69353E+00 | 8.7471E+00 |
| 4 | -0.210166 | 4.12796E-04 | -2.70401E-03 | -2.20458E-02 | -6.19677E-02 | -3.24046E-01 | 0 |
| 6 | -1.02744 | -3.28069E-03 | 4.66075E-03 | 4.47854E-02 | 1.65847E-01 | 2.84522E-01 | 0 |
| 7 | 18.096 | -2.29681E-01 | 4.97632E-01 | 7.14147E-02 | -2.23522E+00 | 2.68362E+00 | 1.47665E+00 |
| 8 | -20.241 | -5.83493E-01 | 2.46704E-01 | -1.52896E+00 | 3.48616E+00 | -1.7156E+00 | 0 |
| 9 | -0.263343 | -4.29299E-01 | 4.62472E-01 | -9.45293E-01 | 1.20174E+00 | -6.24587E-01 | 0 |
| 10 | -79.4962 | -4.15408E-01 | 9.33003E-01 | -1.28378E+00 | 1.20691E+00 | -5.60991E-01 | 6.85525E-02 |
| 11 | -3.05268 | -3.48302E-01 | 3.92587E-01 | -4.42735E-01 | 5.21271E-01 | -1.91639E-01 | 0 |
| 12 | 14.9738 | -1.33598E-01 | 8.97814E-02 | 1.68387E-02 | -6.01168E-02 | 2.74569E-02 | -3.64822E-03 |
| 13 | -8.28362 | -1.88159E-01 | 1.29827E-01 | -6.922E-02 | 2.29845E-02 | -4.54883E-03 | 3.73653E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0166 mm, and at least 0.0174 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
