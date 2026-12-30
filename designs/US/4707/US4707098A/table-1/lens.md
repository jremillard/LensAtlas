# Albada viewfinder, angular magnification 0.57

- lens: US4707098A/table-1
- source: US4707098A
- example: First embodiment, Table 1, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An Albada finder by Nikon: a small upside-down telescope, a hollow lens in front and a strong lens
at the eye, that makes the scene look smaller. A half mirror on a lens face in the middle shows the
eye a bright frame that is printed near the eyepiece. Only the way of the light from the scene is in
the table here, not the one of the frame.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints k in the form 1 + K. 1 is subtracted here: only then the picture stays clear
  away from the axis.

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.7 | 1.492 |  |
| 2 | 17 | 1 | air | asphere |
| 3 | 20.82 | 1.5 | 1.492 |  |
| 4 | 8.72 | 8.6 | air | asphere |
| 5 | infinity | 3.2 | 1.492 |  |
| 6 | -13.748 | 15 | air | asphere |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are refractive indexes. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.069 | 1.2376E-07 | -9.624E-08 | 2.7546E-10 |
| 4 | 0.232 | 4.7776E-06 | 3.0587E-07 | 2.1416E-08 |
| 6 | 0.874 | -1.6442E-05 | 8.2135E-09 | -1.4158E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.57 |  | 0.0142 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The fourth-order term of the last surface is printed twice, as +0.16442 x 10^-4 in table 1 and as
  -0.16442 x 10^-4 in claim 9. The one of the claim keeps the picture clear at 28 degrees off the
  axis (1.3 dioptres of error instead of 6.6), so it is taken.
- The half mirror is surface 3.
- The light leaves with -1.0 dioptres for a far object. The text asks for about -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
