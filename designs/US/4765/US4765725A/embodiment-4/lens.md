# Single thick lens with one asphere, 10 mm, magnification -1

- lens: US4765725A/embodiment-4
- source: US4765725A
- example: Embodiment 4, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 10
- magnification: -1.0
- numerical_aperture: 0.1037
- wavelength_um: 0.78
- reading: AI

## Description

A thick single lens for scanners and laser diodes, by Canon. The second surface is a sphere around
the middle of the pupil, so points beside the axis are as sharp as the one on it. The aspheric front
removes the rest.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, a common laser diode. The patent names only a laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.61246 from surface 1.
- Stop: surface 1.
- Aperture: numerical aperture 0.1037. It is the one on the side of the image.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.61246 | 4.38754 | 1.78175 | asphere |
| 2 | -4.38754 | 23.43 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.06935E-03 | -4.32588E-04 | -3.61635E-05 | -1.20184E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Embodiment 4, in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Embodiment 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the image is not printed, it was calculated.
- Ray trace: the light on the axis comes together with a path difference of 0.01 wavelengths up to a
  numerical aperture of 0.1037, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
