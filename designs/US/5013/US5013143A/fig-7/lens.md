# Single plastic lens for optical discs, for diverging light, NA 0.47

- lens: US5013143A/fig-7
- source: US5013143A
- example: FIG. 7, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- numerical_aperture: 0.469
- wavelength_um: 0.78
- reading: AI

## Description

An acrylic lens of one element for reading compact discs, by Combined Optical Industries. Both
surfaces are aspheric. It takes the light straight from the laser, without another lens in front.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.11 from surface 1.
- Stop: surface 1.
- Aperture: numerical aperture 0.4687. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5 | 3 | 1.4848 | asphere |
| 2 | -1.34174694 | 2.11403851 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.7089737 | 5.26050195E-03 | -3.27078542E-04 | 2.29074906E-05 | -9.47253292E-07 |
| 2 | -2.95289956 | 8.69752098E-03 | -2.43576402E-03 | 5.09678603E-04 | -5.30418995E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 2.11403851 | mm | 0.00846 | printed | table, FOCAL LENGTH BVFL, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light comes together within 0.0002 wavelengths.
- The patent prints P, which is 1 + K. The back radius is printed without a sign; the lens bulges on
  both sides, so it is negative here, and so are the printed terms B4 to B10.
- The table was read by an AI from the text of the patent and traced before it was taken.
