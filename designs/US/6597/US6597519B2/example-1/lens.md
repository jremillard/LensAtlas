# Very small disc lens for direct laser light, NA 0.62

- lens: US6597519B2/example-1
- source: US6597519B2
- example: Example 1
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.567
- magnification: -0.166667
- numerical_aperture: 0.62
- wavelength_um: 0.65
- reading: AI

## Description

A tiny plastic lens for reading optical discs. It takes the light straight from the laser, through a
beam splitter, and has two aspheric surfaces. It is so short that heat changes its focus very
little. The disc has no cover: the light is focused on its front. From Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.44 from surface 1.
- Stop: surface 3.
- Aperture: numerical aperture 0.62. It is printed for the side of the image.
- Field: image heights up to 0.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.5 | 1.5141 | beam splitter |
| 2 | infinity | 0.1 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 0.3669 | 0.45 | 1.4989 | asphere |
| 5 | -0.7303 | 0.43 | air | asphere |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.59518 | -4.157E-01 | -6.9675E-01 | -4.7751E+00 | -4.042E+00 |
| 5 | -10.123 | 9.8571E-01 | -6.4146E+00 | 2.654E+01 | -4.401E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.567 | mm | 0.00227 | printed | table header |
| m | magnification |  | -0.166667 |  | 0.0007 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.62 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.166667), and the patent
  gives the numerical aperture where the picture is.
