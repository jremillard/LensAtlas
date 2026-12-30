# Lens of an optical disc drive, one aspheric element, f = 4.2 mm, NA 0.45, magnification -1/4.7

- lens: US4768867A/embodiment-7
- source: US4768867A
- example: Embodiment 7
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2128
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

One thick lens with two aspheric surfaces by Canon. It takes the light of a laser diode and focuses
it through the cover of the disc, without a collimator. A long free space to the disc was the aim.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 22.8448 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.09574.
- Field: image heights up to 0.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.82454 | 5.4 | 1.78569 | asphere |
| 2 | -9.11132 | 1.71 | air | asphere |
| 3 | infinity | 1.2 | 1.55 | cover of the disc |
| 4 | infinity | 0.0002132591 | air | recorded layer |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0267973 | -1.01679E-04 | -1.38054E-03 | -9.30233E-05 | -8.5267E-05 | 1.74679E-05 | -3.02533E-06 | -6.18567E-07 | -4.04551E-07 |
| 2 | -38.1392 | 0 | 2.83259E-03 | 0 | -1.35006E-04 | 0 | -4.34036E-06 | 0 | 5.11091E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.0168 | printed | Table 7A |
| magnification | magnification |  | -0.212766 |  | 0.000851 | printed | Table 7A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated from the printed magnification. The rays then
  meet on the recorded layer behind the printed working distance and cover, which proves it.
- Between the laser and the lens stands a prism, 7.5 mm thick with the index 1.51. The patent does
  not give its place, so it is left out. With the prism the laser stands 2.53 mm further away.
- The numerical aperture at the image is 0.45. At the laser it is smaller by the magnification.
- The odd terms are called A' to D' in the patent, the even ones B to E.
- The table was read by an AI from the text of the patent and traced before it was taken.
