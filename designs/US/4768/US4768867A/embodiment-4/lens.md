# Lens of an optical disc drive, one aspheric element, f = 5 mm, NA 0.45, magnification -1/4

- lens: US4768867A/embodiment-4
- source: US4768867A
- example: Embodiment 4
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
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

- Object at a distance of 24.0932 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.11250.
- Field: image heights up to 0.225.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.19616 | 6.93209 | 1.78569 | asphere |
| 2 | -16.81808 | 1.84145 | air | asphere |
| 3 | infinity | 1.2 | 1.55 | cover of the disc |
| 4 | infinity | 2.7267e-06 | air | recorded layer |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0276616 | -9.32541E-04 | -3.3232E-05 | 1.87748E-07 | -1.80221E-07 |
| 2 | -52.8127 | 8.47133E-03 | -4.40726E-04 | 5.365E-05 | 1.12806E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.02 | printed | Table 4A |
| magnification | magnification |  | -0.25 |  | 0.001 | printed | Table 4A |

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
