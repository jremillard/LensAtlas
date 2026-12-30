# Viewfinder, 5 elements, angular magnification 0.47 to 1.05

- lens: US5052787A/example-2
- source: US5052787A
- example: Example 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Zoom finder". It has 5 elements, 6 of the
surfaces are aspheric. The angular magnification is 0.47 to 1.05. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.47 | 1.005 | 12.786 |
| 2 | 1.052 | 8.4 | 2.367 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.092 | 6.064 | 1.49186 / 57.4 | element 1, asphere |
| 2 | -80.832 | d2 | air | asphere |
| 3 | -22.152 | 1.4 | 1.49186 / 57.4 | element 2, asphere |
| 4 | 7.293 | d4 | air | asphere |
| 5 | -179.056 | 1 | 1.49186 / 57.4 | element 3, asphere |
| 6 | 33.414 | 9.36 | air |  |
| 7 | infinity | 0.5 | 1.49186 / 57.4 | element 4 |
| 8 | infinity | 0.45 | air |  |
| 9 | 21.5 | 1.435 | 1.49186 / 57.4 | element 5, asphere |
| 10 | -63.118 | 10 | air |  |
| 11 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.75969 | -1.34854E-05 | 8.30418E-09 | 2.92583E-09 | -1.40754E-11 |
| 2 | -351.146 | -6.15704E-05 | 9.40569E-07 | -5.03263E-09 | 8.44372E-12 |
| 3 | -0.54508 | 6.25642E-05 | 2.48782E-06 | -2.43062E-08 | 6.8118E-11 |
| 4 | -2.56267 | -2.92764E-05 | 3.99482E-05 | -1.20998E-06 | 2.15666E-08 |
| 5 | 92.3758 | -1.41267E-04 | 1.43477E-05 | -1.79426E-07 | 1.22857E-09 |
| 9 | 0.03788 | 0 | 0 | -6.86433E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.47 |  | 0.0098 | printed | Example 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.052 |  | 0.0144 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 7 and 8 are a plane plate with the frame of the picture on it. The frame is seen by
  reflection at surface 6, which is a half mirror; here the light goes straight through.
- With the printed numbers the light leaves with -1, -0.54 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
