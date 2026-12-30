# Disc lens for direct laser light, NA 0.47

- lens: US4765723A/embodiment-2
- source: US4765723A
- example: Embodiment 2
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- magnification: -0.17
- numerical_aperture: 0.47
- wavelength_um: 0.8
- reading: AI

## Description

A single lens for optical disc players that needs no collimator: it takes the light straight from
the laser and brings it to a point behind the disc, 5.9 times smaller. A thin layer of plastic on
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
| 1 | infinity | 6.45 | air | window of the laser |
| 2 | 1.6576 | 0.007 | 1.51539 | thin plastic layer, asphere |
| 3 | 1.6576 | 1.422 | 2.14 |  |
| 4 | -1.9751 | 0.54 | air |  |
| 5 | infinity | 0.267 | 1.57147 | disc |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.0762E-01 | -1.3173E-01 | -6.4485E-02 | -3.6803E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |
| m | magnification |  | -0.17 |  | 0.002 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are scaled so that the focal length is 1.
- The table begins with the window of the laser. Light starts at its left side: only then the
  printed magnification and the image at the far side of the disc come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.47 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.17), and the patent gives
  the numerical aperture where the picture is.
