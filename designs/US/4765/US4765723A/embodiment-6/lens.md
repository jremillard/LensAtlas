# Disc lens for direct laser light, NA 0.47

- lens: US4765723A/embodiment-6
- source: US4765723A
- example: Embodiment 6
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- magnification: -0.22
- numerical_aperture: 0.47
- wavelength_um: 0.8
- reading: AI

## Description

A single lens for optical disc players that needs no collimator: it takes the light straight from
the laser and brings it to a point behind the disc, 4.5 times smaller. A thin layer of plastic on
the first glass surface has the aspheric shape. The window of the laser and the disc are part of the
table. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.067 from surface 1, in a medium 1.49.
- Stop: not given in the text. Use surface 2. No expected value depends on it.
- Aperture: numerical aperture 0.47. It is printed for the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.293 | air | window of the laser |
| 2 | 1.2169 | 0.007 | 1.51539 | thin plastic layer, asphere |
| 3 | 1.2169 | 1.333 | 2.05 |  |
| 4 | -3.3292 | 0.487 | air | asphere |
| 5 | infinity | 0.267 | 1.57147 | disc |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.4089E-01 | -5.7431E-02 | -5.626E-02 | -1.8309E-03 |
| 4 | 0 | 1.4537E-01 | -3.1199E-01 | 9.5588E-04 | 4.0854E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |
| m | magnification |  | -0.22 |  | 0.002 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are scaled so that the focal length is 1.
- The table begins with the window of the laser. Light starts at its left side: only then the
  printed magnification and the image at the far side of the disc come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.47 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.22), and the patent gives
  the numerical aperture where the picture is.
