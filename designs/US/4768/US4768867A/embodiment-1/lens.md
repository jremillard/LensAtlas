# Lens of an optical disc drive, one aspheric element, f = 5 mm, NA 0.45, magnification -1/4.43

- lens: US4768867A/embodiment-1
- source: US4768867A
- example: Embodiment 1
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2257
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

- Object at a distance of 26.5705 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.10158.
- Field: image heights up to 0.225.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.18849 | 6.87 | 1.80338 | asphere |
| 2 | -26.4066 | 1.701 | air | asphere |
| 3 | infinity | 1.2 | 1.55 | cover of the disc |
| 4 | infinity | 2.73084e-05 | air | recorded layer |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0193697 | -8.6529E-04 | -3.17391E-05 | 1.65843E-08 | -1.7513E-07 |
| 2 | -191.631 | 9.29888E-03 | -2.67542E-04 | 7.29102E-06 | 3.06976E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.02 | printed | Table 1A |
| magnification | magnification |  | -0.225734 |  | 0.000903 | printed | Table 1A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives nc = 1.2 and tc = 1.55. They are exchanged, as the other embodiments show.
- The object distance is not printed. It is calculated from the printed magnification. The rays then
  meet on the recorded layer behind the printed working distance and cover, which proves it.
- Between the laser and the lens stands a prism, 7.5 mm thick with the index 1.51. The patent does
  not give its place, so it is left out. With the prism the laser stands 2.53 mm further away.
- The numerical aperture at the image is 0.45. At the laser it is smaller by the magnification.
- The odd terms are called A' to D' in the patent, the even ones B to E.
- The table was read by an AI from the text of the patent and traced before it was taken.
