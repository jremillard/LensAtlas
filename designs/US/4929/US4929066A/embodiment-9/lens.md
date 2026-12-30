# Telecentric copying lens, 11 elements, magnification -1

- lens: US4929066A/embodiment-9
- source: US4929066A
- example: Table 10, Ninth Embodiment in text.md
- type: copying lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2057.2
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A telecentric copying lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Telecentric
image-forming optical system for large image size". It has 11 elements with spherical surfaces only.
The magnification is -1. The distance between object and image is 417.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 111.37 from surface 1.
- Stop: 4.3 behind surface 9, the middle of the space.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 12 mm
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 457.4 | 3.5 | 1.648 / 33.8 | element 1 |
| 2 | 120 | 12.5 | 1.694 / 53.8 | element 2 |
| 3 | -144.7 | 0.5 | air |  |
| 4 | 59.35 | 16 | 1.694 / 53.8 | element 3 |
| 5 | 1850 | 22.65 | air |  |
| 6 | -78.75 | 5 | 1.62 / 60.3 | element 4 |
| 7 | -30.2 | 1.8 | 1.595 / 35.5 | element 5 |
| 8 | 41.15 | 30.8 | air |  |
| 9 | 98.9 | 8.6 | 1.62 / 60.3 | element 6 |
| 10 | -98.9 | 30.7 | air |  |
| 11 | -42.1 | 5 | 1.62 / 60.3 | element 7 |
| 12 | -19 | 1.8 | 1.613 / 37 | element 8 |
| 13 | 82.6 | 22.65 | air |  |
| 14 | infinity | 16 | 1.694 / 53.8 | element 9 |
| 15 | -60.55 | 0.5 | air |  |
| 16 | 144.7 | 12.5 | 1.694 / 53.8 | element 10 |
| 17 | -120 | 3.5 | 1.651 / 38.2 | element 11 |
| 18 | -457.4 | 111.813 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| total | distance from the object to the image |  | 417.44 | mm | 0.5 | printed | Table 10, Ninth Embodiment in text.md |
| magnification | magnification |  | -1 |  | 0.002 | printed | Table 10, Ninth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A copying lens that is telecentric on both sides: the light passes the middle of the lens
  parallel, and the whole system has almost no power (its focal length is 2057 mm, very sensitive to
  every digit).
- The table gives a distance of 417.18 mm between object and image, the patent prints 417.44.
- Stop: the patent names none. The lens is telecentric, so the stop is taken in the middle lens,
  where the light of all points crosses.
- The table was read by an AI from the text of the patent and traced before it was taken.
