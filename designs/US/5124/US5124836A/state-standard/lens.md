# Viewfinder with a liquid crystal mirror, 0.951 times

- lens: US5124836A/state-standard
- source: US5124836A
- example: Table 1, state standard in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus that zooms with a mirror of variable power: a layer of liquid crystal in the
shape of a Fresnel lens, in front of a mirror, changes its power with the voltage and keeps the
picture sharp while the second group moves. This is the standard setting. It shows the scene 0.951
times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -193.17 | 1.56 | 1.49216 / 57.5 | element 1 |
| 2 | 19.61 | 13.98 | air |  |
| 3 | 27.01 | 2 | 1.72916 / 54.7 | element 2 |
| 4 | -70.25 | 1.21 | air |  |
| 5 | -13.2 | 1.34 | 1.80518 / 25.4 | element 3 |
| 6 | -56.34 | 1 | air |  |
| 7 | 60.59 | 3 | 1.49216 / 57.5 | element 4 |
| 8 | -11.12 | 77.32 | air | asphere |
| 9 | 40.96 | 2 | 1.51633 / 64.2 | element 5 |
| 10 | -40.96 | 78.65 | air | mirror behind it, element passed twice |
| 11 | 33.76 | 1 | 1.49216 / 57.5 | element 6 |
| 12 | -37.3 | 0.01 | 1.5657 | element 7 |
| 13 | infinity | 0.02 | 1.6 | quarter-wave plate and mirror, passed twice |
| 14 | infinity | 0.01 | 1.5657 | element 8 |
| 15 | 37.3 | 1 | 1.49216 / 57.5 | element 9 |
| 16 | -33.76 | 65.95 | air |  |
| 17 | 34.77 | 3.92 | 1.49216 / 57.5 | element 10 |
| 18 | -34.77 | 0.15 | air |  |
| 19 | 15.66 | 2.94 | 1.49216 / 57.5 | element 11, asphere |
| 20 | 19.36 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 9.98E-05 | -2.77E-07 | 9.06E-09 |
| 19 | 0 | -1.2198E-05 | -4.3095E-08 | -3.2416E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.951 |  | 0.0095 | printed | Table 1, state standard in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.939; the light reaches the eye with -0.75
  diopters.
- Drawn unfolded: the third group (surfaces 9 and 10) and the fourth group (11 to 16) each have a
  mirror on their back, so the light passes their lenses twice, and they stand here twice with radii
  reversed.
- The index of the liquid crystal, 1.5657, is the mean of the two passes of the light. It is
  calculated from the printed focal length of the fourth group, 40 mm. The patent prints 1.5 to 1.7
  for the crystal itself; each part of the light meets a different index on its way back.
- The patent prints d14 = 69.95. With 65.95, one digit different, the printed distance between the
  fourth and the fifth group (66.91) follows, and so do the three printed magnifications; with 69.95
  they are 11 percent too small. Read as 65.95.
- The liquid crystal surface is a Fresnel surface; here it is an ordinary sphere of the same radius.
- The patent prints -0.507 diopters.
- The table was read by an AI from the text of the patent and traced before it was taken.
