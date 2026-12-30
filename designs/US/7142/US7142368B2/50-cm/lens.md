# Phone camera lens with a liquid lens for focusing, set to 50 cm

- lens: US7142368B2/50-cm
- source: US7142368B2
- example: Tables 1 to 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for phones by Samsung without moving parts. Two liquids that do not mix fill the first
lens. A voltage bends the border between them, and that sets the focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.808.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.73318 | 0.85 | 1.530 | asphere |
| 3 | infinity | 0.357 | 1.35 | liquid 1 |
| 4 | -27.959 | 0.143 | 1.45 | liquid 2 |
| 5 | infinity | 0.55 | 1.530 |  |
| 6 | -21.51935 | 0.74807 | air | asphere |
| 7 | -0.96679 | 0.65 | 1.608 | asphere |
| 8 | -1.04457 | 0.1 | air | asphere |
| 9 | 4.05002 | 1.320015 | 1.530 | asphere |
| 10 | 2.24942 | 0.82298 | air | asphere |
| 11 | infinity | 0.55 | 1.517 | cover glass |
| 12 | infinity | 0.677388 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.045245 | 7.74796E-03 | 8.4495E-03 | -1.29965E-02 | 8.14267E-03 | -1.42054E-03 |
| 6 | 0 | -1.82173E-02 | 1.19808E-02 | -2.67056E-02 | 2.54854E-02 | -5.82323E-03 |
| 7 | -0.848127 | 3.06269E-02 | 8.0119E-03 | 6.48158E-02 | -2.95118E-02 | 3.69651E-03 |
| 8 | -2.483518 | -1.09113E-01 | 5.38957E-02 | 1.30828E-02 | -6.80272E-03 | 5.75392E-04 |
| 9 | -4.81634 | -2.09989E-02 | 1.3653E-02 | -4.36719E-03 | 6.59467E-04 | -3.97278E-05 |
| 10 | -11.908208 | -3.3809E-02 | 1.33252E-02 | -2.78504E-03 | 2.79674E-04 | -1.1641E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface |  | 0.677388 | mm | 0.08 | printed | Tables 1 and 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed focal length of 4.7 mm divided by the printed F-number of 2.6.
- The first line of the aspheric table repeats the curvature of each surface. The line A is the
  conic constant and the lines B to F are the terms of the powers 4 to 12: with this reading the
  light on the axis comes together within 0.07 wavelengths, and out to 30 degrees off the axis
  within 0.08 mm.
- The paraxial image lies 0.619 mm behind the cover glass, the picture plane at 0.677 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
