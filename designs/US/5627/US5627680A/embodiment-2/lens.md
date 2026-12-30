# Eyepiece, 4 elements, 14.5 mm

- lens: US5627680A/embodiment-2
- source: US5627680A
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.5
- f_number: not given
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece including an aspherical lens surface". It
has 4 elements and one aspheric surface. The focal length is 14.5 mm, with a half field of 29.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 16.5 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3338.8 | 4 | 1.491 / 57.6 | element 1 |
| 2 | -18 | 0.2 | air | asphere |
| 3 | -100 | 3.8 | 1.713 / 53.9 | element 2 |
| 4 | -20 | 0.2 | air |  |
| 5 | 19.6 | 7.7 | 1.62 / 60.1 | element 3 |
| 6 | -18 | 2 | 1.805 / 25.3 | element 4 |
| 7 | 40 | 6.609994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.42 | 1.3E-05 | -8.9E-08 | 1.8E-09 | -8.5E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.5 | mm | 0.058 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the eye: the patent prints the eye relief, and its aberrations are traced from the
  eye.
- The patent writes 1 - kappa y²/R² in its formula, so K is kappa - 1.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
