# Viewfinder, 3 elements, 27.262 mm

- lens: US5034763A/embodiment-1
- source: US5034763A
- example: Embodiment 1, in text.md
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

- Object at a distance of 0 from surface 1.
- Stop: surface 7.
- Aperture: 4 mm diameter at the stop.
- Field: object heights up to 5.379.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.9673 | 41.5 | 1.49216 / 57.5 | element 1 |
| 2 | infinity | 2.1768 | air |  |
| 3 | 12.0898 | 3 | 1.49216 / 57.5 | element 2 |
| 4 | 511.1368 | 0.2 | air |  |
| 5 | 8.9697 | 2 | 1.49216 / 57.5 | element 3, asphere |
| 6 | 7.3025 | 13.5 | air |  |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -6.955E-05 | -1.2929E-06 | -1.5034E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.262 | mm | 0.109 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is the eyepiece only. Object: the intermediate image of the viewfinder, which touches
  surface 1. The light then leaves with a convergence of -0.50 dioptres (1/m; negative: as from an
  object in front of the eye).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
