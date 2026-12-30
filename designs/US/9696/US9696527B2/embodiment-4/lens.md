# Projection lens, 6 elements, 11.4 mm, f/1.55

- lens: US9696527B2/embodiment-4
- source: US9696527B2
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.4
- f_number: 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sintai Optical and Asia Optical from the patent "Projection lens". It has 6
elements with 8 aspheric surfaces. The focal length is 11.4 mm at f/1.55.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.604 | 5.011 | 1.53116 / 56.07 | asphere |
| 2 | 13.013 | 0.1 | air | asphere |
| 3 | 4.911 | 2.2 | 1.84666 / 23.82 | asphere |
| 4 | 4.863 | 4.609 | air | asphere |
| 5 | infinity | 1.582 | air | stop |
| 6 | -5.906 | 1.2 | 1.84666 / 23.82 |  |
| 7 | 60.494 | 3.34 | 1.816 / 46.62 |  |
| 8 | -9.886 | 0.1 | air |  |
| 9 | 26.101 | 5 | 1.53116 / 56.07 | asphere |
| 10 | -10.154 | 0.1 | air | asphere |
| 11 | 15.805 | 4 | 1.53116 / 56.07 | asphere |
| 12 | 203.937 | 0.4 | air | asphere |
| 13 | infinity | 13 | 1.7433 / 49.22 | plane plate |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 1.1 | 1.5 / 61.61 | plane plate |
| 16 | infinity | 0.3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 18.122 | 7.2607E-04 | -1.2056E-05 | 2.2546E-07 | -2.2741E-09 | 1.1716E-11 |
| 2 | 1.4954 | 9.8909E-04 | -1.9474E-05 | 1.0574E-06 | 0 | 0 |
| 3 | -0.90214 | 7.2608E-05 | -7.1677E-06 | 5.5097E-07 | 2.9984E-08 | -4.2958E-10 |
| 4 | -1.5426 | 3.8482E-04 | -6.9597E-06 | 2.0688E-06 | 0 | 0 |
| 9 | -2.3314 | -4.6089E-05 | -1.0805E-06 | 1.1622E-08 | 1.8146E-10 | -1.0699E-11 |
| 10 | 0.48535 | 1.3026E-04 | 1.5653E-06 | -4.0172E-10 | 3.1842E-10 | -3.2575E-12 |
| 11 | -1.6177 | -8.9472E-06 | 3.662E-07 | -3.8505E-09 | -2.1644E-10 | 3.0645E-13 |
| 12 | 440.5 | -3.093E-05 | -5.7423E-07 | -1.5939E-08 | -2.2584E-11 | 2.3708E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.114 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints most indices with two or three decimals only. The Abbe numbers name the glasses,
  so the five-digit indices of these glasses are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
