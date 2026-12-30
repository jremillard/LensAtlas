# Projection lens, 6 elements, 11.4 mm, f/1.55

- lens: US9696527B2/embodiment-3
- source: US9696527B2
- example: Embodiment 3, in text.md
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
| 1 | 299.039 | 4.918 | 1.53116 / 56.07 | asphere |
| 2 | 29.775 | 0.1 | air | asphere |
| 3 | 4.766 | 2.2 | 1.61422 / 25.57 | asphere |
| 4 | 5.07 | 5.734 | air | asphere |
| 5 | infinity | 1.515 | air | stop |
| 6 | -5.453 | 1.2 | 1.80809 / 22.76 |  |
| 7 | 448.529 | 3.5 | 1.83481 / 42.71 |  |
| 8 | -11.1 | 0.1 | air |  |
| 9 | 78.659 | 3.767 | 1.53116 / 56.07 | asphere |
| 10 | -9.705 | 0.1 | air | asphere |
| 11 | 10.321 | 4 | 1.53116 / 56.07 | asphere |
| 12 | 47.943 | 0.5 | air | asphere |
| 13 | infinity | 13 | 1.7433 / 49.22 | plane plate |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 1.1 | 1.5 / 61.61 | plane plate |
| 16 | infinity | 0.3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -23.189 | 9.6213E-04 | -1.677E-05 | 2.9495E-07 | -2.8612E-09 | 1.3917E-11 |
| 2 | 10.421 | 1.7246E-03 | -4.0045E-05 | 9.2484E-07 | 0 | 0 |
| 3 | -0.82103 | 8.1383E-05 | 3.4126E-06 | -8.8255E-07 | 6.1889E-08 | -7.892E-10 |
| 4 | -3.6533 | 1.3797E-03 | -3.7598E-05 | 9.6977E-07 | 0 | 0 |
| 9 | 40.785 | 1.759E-04 | -3.2927E-06 | 1.5225E-08 | 4.9019E-10 | -1.3351E-11 |
| 10 | 0.464 | 2.2535E-04 | 3.1789E-07 | 3.124E-08 | 2.7552E-10 | -3.6157E-12 |
| 11 | -0.97562 | 2.3645E-05 | -5.5961E-07 | 3.2395E-09 | -1.4711E-11 | -3.7821E-12 |
| 12 | 13.129 | 7.5847E-06 | -2.9991E-07 | -2.3462E-08 | -2.0893E-10 | 1.2476E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.114 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints most indices with two or three decimals only. The Abbe numbers name the glasses,
  so the five-digit indices of these glasses are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
