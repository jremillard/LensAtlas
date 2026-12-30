# Relay of an endoscope with six plastic and glass rods, 1 : 1

- lens: US5568312A/example
- source: US5568312A
- example: Preferred embodiment of FIG. 1 and FIG. 2
- type: relay lens
- elements: 30
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay carries the picture through the long tube of a rigid endoscope. This one is by Symbiosis.
Six equal rods of glass with molded plastic ends work in three pairs, and each pair turns the
picture over once. The cement between plastic and glass is formed like a lens and helps to correct
the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.5 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0833.
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.386 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 2 | 6.199 | 0.936 | 1.541 / 43.8 | cement, asphere |
| 3 | infinity | 26.72 | 1.517 / 64.2 | glass rod |
| 4 | infinity | 0.936 | 1.541 / 43.8 | cement |
| 5 | -6.199 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 6 | -16.386 | 0.5 | air | asphere |
| 7 | 16.386 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 8 | 6.199 | 0.936 | 1.541 / 43.8 | cement, asphere |
| 9 | infinity | 26.72 | 1.517 / 64.2 | glass rod |
| 10 | infinity | 0.936 | 1.541 / 43.8 | cement |
| 11 | -6.199 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 12 | -16.386 | 1 | air | asphere |
| 13 | 16.386 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 14 | 6.199 | 0.936 | 1.541 / 43.8 | cement, asphere |
| 15 | infinity | 26.72 | 1.517 / 64.2 | glass rod |
| 16 | infinity | 0.936 | 1.541 / 43.8 | cement |
| 17 | -6.199 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 18 | -16.386 | 0.5 | air | asphere |
| 19 | 16.386 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 20 | 6.199 | 0.936 | 1.541 / 43.8 | cement, asphere |
| 21 | infinity | 26.72 | 1.517 / 64.2 | glass rod |
| 22 | infinity | 0.936 | 1.541 / 43.8 | cement |
| 23 | -6.199 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 24 | -16.386 | 1 | air | asphere |
| 25 | 16.386 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 26 | 6.199 | 0.936 | 1.541 / 43.8 | cement, asphere |
| 27 | infinity | 26.72 | 1.517 / 64.2 | glass rod |
| 28 | infinity | 0.936 | 1.541 / 43.8 | cement |
| 29 | -6.199 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 30 | -16.386 | 0.5 | air | asphere |
| 31 | 16.386 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 32 | 6.199 | 0.936 | 1.541 / 43.8 | cement, asphere |
| 33 | infinity | 26.72 | 1.517 / 64.2 | glass rod |
| 34 | infinity | 0.936 | 1.541 / 43.8 | cement |
| 35 | -6.199 | 10.257 | 1.585 / 30.3 | polycarbonate, asphere |
| 36 | -16.386 | 0.1602842 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.048 |
| 2 | 0.56 |
| 5 | 0.56 |
| 6 | 0.048 |
| 7 | 0.048 |
| 8 | 0.56 |
| 11 | 0.56 |
| 12 | 0.048 |
| 13 | 0.048 |
| 14 | 0.56 |
| 17 | 0.56 |
| 18 | 0.048 |
| 19 | 0.048 |
| 20 | 0.56 |
| 23 | 0.56 |
| 24 | 0.048 |
| 25 | 0.048 |
| 26 | 0.56 |
| 29 | 0.56 |
| 30 | 0.048 |
| 31 | 0.048 |
| 32 | 0.56 |
| 35 | 0.56 |
| 36 | 0.048 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.02 | printed | description of figures 1 and 2: each of three equal pairs inverts the picture once |
| bf | distance from the last surface to the image |  | 0.5 | mm | 0.4 | printed | half of the printed gap d1 of 1.00 between the pairs |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cement is printed 1.458 at the first end of the rod and 1.541 at the second, with
  the same Abbe number of 43.8 and the text calling them the same cement. 1.541 is right: with it
  each pair shows a picture 0.44 mm behind an object 0.44 mm in front of it, which fits the printed
  gap of 1.00 mm between the pairs. With 1.458 the picture would lie 10 mm behind.
- Object distance: half of the gap between the pairs, 0.5 mm.
- The patent prints one rod. The other five are the same, with 0.50 mm inside each pair and 1.00 mm
  between the pairs.
- Aperture: the text gives about f/6 in air for the relay; at a magnification of -1 that is 0.0833
  on both sides.
- Field: the plots of the patent go to 3 mm off the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
