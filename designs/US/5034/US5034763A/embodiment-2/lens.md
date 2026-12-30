# Viewfinder, 3 elements, 27.262 mm

- lens: US5034763A/embodiment-2
- source: US5034763A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27.262
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Viewfinder optical system". It has 3
elements and one aspheric surface. The focal length is 27.262 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8 from surface 1.
- Stop: surface 7.
- Aperture: 4 mm diameter at the stop.
- Field: object heights up to 5.379.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.495 | 33.5 | 1.49216 / 57.5 | element 1 |
| 2 | infinity | 2.7041 | air |  |
| 3 | 14.168 | 2.35 | 1.49216 / 57.5 | element 2 |
| 4 | 102.195 | 0.2 | air |  |
| 5 | 6.8205 | 2 | 1.49216 / 57.5 | element 3, asphere |
| 6 | 6.056 | 13.5 | air |  |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -6.7287E-05 | -1.2514E-07 | -7.2638E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.262 | mm | 0.109 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is the eyepiece only. Object: the intermediate image of the viewfinder, 8 mm in front of
  surface 1. The light then leaves with a convergence of -0.50 dioptres (1/m; negative: as from an
  object in front of the eye).
- The patent prints D1 = 54.25 as the distance from the intermediate image to the eye, which would
  put the image at surface 1 and give -11 dioptres. The printed D2 = 30.45, the length of the prism
  section in air, needs 8 mm more, and with them the light leaves with -0.50 dioptres as in the
  other embodiments. So D1 is a misprint for 62.25.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
