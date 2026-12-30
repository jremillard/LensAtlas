# Albada viewfinder, angular magnification 0.40

- lens: US4707098A/table-2a
- source: US4707098A
- example: Second embodiment, wide angle side, Table 2A, in text.md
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
| 1 | -243.63 | 1.5 | 1.49108 |  |
| 2 | 11.801 | 17.4 | air | asphere |
| 3 | 64.829 | 2 | 1.49108 |  |
| 4 | 316.891 | 14.8 | air |  |
| 5 | infinity | 2.8 | 1.49108 |  |
| 6 | -37.075 | 15 | air | asphere |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are refractive indexes. The patent prints no Abbe numbers.

| surface | K | A4 | A8 | A10 |
|---|---|---|---|---|
| 2 | -0.82 | 1E-05 | 0 | 0 |
| 6 | -29.2 | -4.5E-05 | 3E-09 | 1E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | text |
| length | length from the first to the last lens surface |  | 38.5 | mm | 0.06 | printed | text, "full length of the finder" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C4 of surface 2 is printed as "0.1". It must be 0.1 x 10^-4, as in table 2B.
- The half mirror is surface 3.
- The printed magnification has one digit; the table gives 0.42.
- The light leaves with -0.8 dioptres for a far object. The text asks for about -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
