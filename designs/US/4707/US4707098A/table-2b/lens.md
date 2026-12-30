# Albada viewfinder, angular magnification 0.60

- lens: US4707098A/table-2b
- source: US4707098A
- example: Second embodiment, telephoto side, Table 2B with the rest of Table 2A, in text.md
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
| 1 | 120 | 1 | 1.49108 |  |
| 2 | 15.1 | 4.5 | air | asphere |
| 3 | 64.829 | 2 | 1.49108 |  |
| 4 | 316.891 | 14.8 | air |  |
| 5 | infinity | 2.8 | 1.49108 |  |
| 6 | -37.075 | 15 | air | asphere |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are refractive indexes. The patent prints no Abbe numbers.

| surface | K | A4 | A8 | A10 |
|---|---|---|---|---|
| 2 | -0.64 | 1E-05 | 0 | 0 |
| 6 | -29.2 | -4.5E-05 | 3E-09 | 1E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.6 |  | 0.055 | printed | text |
| length | length from the first to the last lens surface |  | 25.1 | mm | 0.06 | printed | text, "full length of the finder" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the telephoto side the first lens is exchanged. Table 2B prints only this lens; the others are
  those of table 2A.
- Claim 11 prints other numbers for this side. They are a copy of table 2A; the length 25.1 of the
  text belongs to table 2B.
- The printed magnification has one digit; the table gives 0.65.
- The light leaves with -1.0 dioptres for a far object. The text asks for about -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
