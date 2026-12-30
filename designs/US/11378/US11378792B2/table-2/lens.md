# Microscope objective for a smartphone microscope, 30x, NA 0.2

- lens: US11378792B2/table-2
- source: US11378792B2
- example: Numerical data 2, Table 2, in text.md
- type: microscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -30
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: AI

## Description

The objective of a small microscope that is laid under a smartphone, by MIL-KIN Inc., from the
patent "Optical system for microscope, and microscope in which same is used". It makes a first image
30 times as large as the specimen; two more lens groups, one of them in the phone, take it to the
sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1 from surface 1, in a medium 1.52308.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.2.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air | cover glass, rear face |
| 2 | -3.72 | 2.8 | 1.78590 / 44.2 |  |
| 3 | -3.734 | 0.29 | air |  |
| 4 | 10.031 | 3.6 | 1.51633 / 64.1 |  |
| 5 | -8.71 | 2.32 | air |  |
| 6 | 38.611 | 1.07 | 1.75520 / 27.5 |  |
| 7 | 5.471 | 3.59 | 1.48749 / 70.2 |  |
| 8 | -8.714 | 16.41 | air |  |
| 9 | 9.047 | 3 | 1.68948 / 31.0 | asphere |
| 10 | 8.957 | 11.12 | air | asphere |
| 11 | infinity | 140 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | 0.139 | 2.46E-04 |
| 10 | 0.853 | 3.63E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -30 |  | 0.6 | printed | Table 5 |
| bf | paraxial image distance from the last surface |  | 140 | mm | 3 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheres: the patent prints one term, "A_2", and no formula for it. It is taken as the term with
  r^4. As a term with r² it would give a magnification of 30.7 and an image 144 mm behind the last
  surface; with r^4 it is 30.5 and 142.6, and the light on the axis meets within 0.004 waves.
- The magnification differs from the printed 30 by 1.5 %, the image distance by 1.8 %.
- The specimen touches the front face of the cover glass, 1 mm thick.
- The surfaces are in the order of the patent, from the specimen.
- The table was read by an AI from the text of the patent and traced before it was taken.
