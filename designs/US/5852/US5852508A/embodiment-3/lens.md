# Lens for writing master discs with ultraviolet laser light, NA 0.4, embodiment 3

- lens: US5852508A/embodiment-3
- source: US5852508A
- example: Embodiment 3, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.4
- wavelength_um: 0.266
- reading: AI

## Description

A lens that focuses an ultraviolet laser beam (266 nm) on the photoresist of a master disc, by Sony.
Both lenses are of quartz. A thin layer of fluororesin on the first surface makes it aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 266 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.774.
- Field: image heights up to 0.05.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1 | 0.05 | 1.430000 | fluororesin, asphere |
| 2 | 3 | 1.9 | 1.4996790000 | fused silica |
| 3 | infinity | 0.3 | air |  |
| 4 | 5.52523 | 1 | 1.4996790000 | fused silica |
| 5 | 16.80428 | 2.786303 | air |  |

The number in the material column is the index at 266 nm.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.740877 | 3.98929E-03 | -1.34266E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image |  | 2.786303 | mm | 0.0111 | printed | text |

## Printed but not compared

- Focal length 4.674 mm: the table gives 4.731 mm, about 1 percent more. The image distance of the
  table fits to six digits and the path difference on the axis is below 0.02 of a wavelength, so the
  table is right and the printed focal length is not exact.
- Back focus 2.7 mm in the text: rounded.
- Exit pupil diameter 4.1 mm: with this focal length it would mean a numerical aperture of 0.43.
- Wavefront error 0.002 waves (rms) on the axis and the plots.

## Notes

- Aperture: the numerical aperture 0.4 at the image is printed. The diameter was calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
