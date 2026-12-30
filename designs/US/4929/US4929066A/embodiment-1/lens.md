# Telecentric copying lens, 7 elements, magnification -1

- lens: US4929066A/embodiment-1
- source: US4929066A
- example: Table 1, First Embodiment in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1801.5
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A telecentric copying lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Telecentric
image-forming optical system for large image size". It has 7 elements with spherical surfaces only.
The magnification is -1. The distance between object and image is 419.38 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 127.39 from surface 1.
- Stop: 4 behind surface 7, the middle of the space.
- Numerical aperture at the object 0.055.
- Field: object heights up to 20.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 352.25 | 6.3 | 1.603 / 65.4 | element 1 |
| 2 | -116.5 | 0.6 | air |  |
| 3 | 45.87 | 14.7 | 1.62 / 63.5 | element 2 |
| 4 | 545 | 21.1 | air |  |
| 5 | -68.9 | 6.3 | 1.616 / 31 | element 3 |
| 6 | 33.95 | 29.3 | air |  |
| 7 | 72 | 8 | 1.486 / 81.8 | element 4 |
| 8 | -72 | 29.3 | air |  |
| 9 | -33.95 | 6.3 | 1.616 / 31 | element 5 |
| 10 | 68.9 | 21.1 | air |  |
| 11 | -545 | 14.7 | 1.62 / 63.5 | element 6 |
| 12 | -45.87 | 0.6 | air |  |
| 13 | 116.5 | 6.3 | 1.603 / 65.4 | element 7 |
| 14 | -352.25 | 127.239 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| total | distance from the object to the image |  | 419.38 | mm | 0.5 | printed | Table 1, First Embodiment in text.md |
| magnification | magnification |  | -1 |  | 0.002 | printed | Table 1, First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A copying lens that is telecentric on both sides: the light passes the middle of the lens
  parallel, and the whole system has almost no power (its focal length is 1801 mm, very sensitive to
  every digit).
- The table gives a distance of 419.23 mm between object and image, the patent prints 419.38.
- Stop: the patent names none. The lens is telecentric, so the stop is taken in the middle lens,
  where the light of all points crosses.
- The table was read by an AI from the text of the patent and traced before it was taken.
