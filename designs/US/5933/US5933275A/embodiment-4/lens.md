# Relay lens system for an endoscope, 1:1, numerical aperture 0.097

- lens: US5933275A/embodiment-4
- source: US5933275A
- example: Embodiment 4, in text.md
- type: relay
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.097
- wavelength_um: 0.5876
- reading: program

## Description

A relay lens system by Olympus Optical Co., Ltd. from the patent "Optical system for non-flexible
endoscopes". It carries the picture of the objective lens through the tube of the endoscope. 3
groups stand one behind the other, and each one pictures its object at the same size and upside
down. The first 2 groups are alike and have no negative lens. The last one corrects the errors of
all. There are 12 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4 from surface 1.
- Stop: 1.61785 behind surface 18, the middle of the space.
- Numerical aperture at the object 0.097.
- Field: object heights up to 2.18.
- Image: surface 23, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.929 | 43.7 | 1.62004 / 30.26 |  |
| 2 | infinity | 2.657 | air |  |
| 3 | 30.2291 | 3 | 1.883 / 40.78 |  |
| 4 | -30.2291 | 2.657 | air |  |
| 5 | infinity | 43.7 | 1.62004 / 36.26 |  |
| 6 | -18.929 | 4 | air |  |
| 7 | infinity | 4 | air | intermediate image |
| 8 | 18.929 | 43.7 | 1.62004 / 36.26 |  |
| 9 | infinity | 2.657 | air |  |
| 10 | 30.2291 | 3 | 1.883 / 40.78 |  |
| 11 | -30.2291 | 2.657 | air |  |
| 12 | infinity | 43.7 | 1.62004 / 36.26 |  |
| 13 | -18.929 | 4 | air |  |
| 14 | infinity | 4 | air | intermediate image |
| 15 | 18.929 | 43.7 | 1.62004 / 36.26 |  |
| 16 | infinity | 2 | 1.56384 / 60.7 |  |
| 17 | -6.356 | 1 | 1.76182 / 26.55 |  |
| 18 | -12.8029 | 3.2357 | air |  |
| 19 | 12.8029 | 1 | 1.76182 / 26.55 |  |
| 20 | 6.356 | 2 | 1.56384 / 60.7 |  |
| 21 | infinity | 43.7 | 1.62004 / 36.26 |  |
| 22 | -18.929 | 4 | air |  |
| 23 | infinity |  | air | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | -1 |  | 0.004 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not mark it. It says that the pupils on both sides are at infinity, so the
  stop is in the middle of a group. The middle of the last group is taken.
- The Abbe number of surface 1 is printed as 30.26. All other elements of this glass have 36.26, so
  it is probably a misprint. It is kept as printed.
- The printed total length from the object to the image is 312.06. The table gives the same.
- The table was read by a program and not by a person.
