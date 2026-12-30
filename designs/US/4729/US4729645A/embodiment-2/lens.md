# Collimator of one thick lens, 10 mm, NA 0.325

- lens: US4729645A/embodiment-2
- source: US4729645A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.325
- wavelength_um: 0.78
- reading: AI

## Description

A thick single lens that makes the light of a laser diode or LED parallel, or focuses parallel
light, by Canon. The front is flat in the middle with aspheric terms only; the back is a sphere
around the middle of the pupil. So it is free of coma and astigmatism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, a common laser diode. The patent names only a laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.5.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.0593 | 1.80593 | asphere |
| 2 | -8.0593 | 10 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.78789E-04 | -1.47206E-05 | -2.42841E-07 | -2.57976E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Embodiment 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the image is not printed, it was calculated.
- The three embodiments have the same surfaces up to the sixth power. They differ in D and E, for
  the wider aperture.
- Ray trace: the light on the axis comes together with a path difference of 0.03 wavelengths up to a
  numerical aperture of 0.325, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
