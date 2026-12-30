# Single thick lens with one asphere, 5.68 mm, magnification -0.222

- lens: US4765725A/embodiment-1
- source: US4765725A
- example: Embodiment 1, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 5.68
- magnification: -0.22222
- numerical_aperture: 0.187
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

- Object at a distance of 28.821 from surface 1.
- Stop: surface 1.
- Aperture: numerical aperture 0.187. It is the one on the side of the image.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.51116 | 3.42566 | 1.74192 | asphere |
| 2 | -3.42566 | 7.73065 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.00346E-02 | -1.00972E-03 | -1.24189E-04 | -4.47193E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.68 | mm | 0.0227 | printed | Embodiment 1, in text.md |
| magnification | magnification |  | -0.22222 |  | 0.000889 | printed | Embodiment 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the image is not printed, it was calculated.
- Ray trace: the light on the axis comes together with a path difference of 0.00 wavelengths up to a
  numerical aperture of 0.187, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
