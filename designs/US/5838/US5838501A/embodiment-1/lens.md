# Lens for indirect ophthalmoscopy, 1 element, 20 dioptres

- lens: US5838501A/embodiment-1
- source: US5838501A
- example: Table 1 (Embodiment 1) in text.md
- type: indirect ophthalmoscopy lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens by Nikon from the patent "Indirect ophthalmoscopy lens". The doctor holds it in front
of the eye of the patient: it sends the light of the lamp through the pupil and makes a real picture
of the fundus that the doctor sees. The side of the doctor is aspheric, and the glass has little
dispersion. The power is 20 dioptres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 10 mm for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.2 | 15.2 | 1.498 / 82.516 | element 1, asphere |
| 2 | -84.27 | 42.36841 | air | to the pupil of the patient |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6761 | -2.026E-06 | -1.024E-09 | -2.127E-13 | 1.835E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light comes from the side of the doctor here, as for the lighting. The patent numbers the surfaces
  from the patient, so the order is turned around and the signs are changed.
- The patent prints k = 0.3239 in a formula with 1 - k y²/r². So K = k - 1. With it parallel light
  from the side of the doctor is sharp to about 0.01 mm at F/2.5, which proves the aspheric terms.
- The printed ratio of the radius of the asphere to the focal length, -0.664, follows too.
- The table was read by an AI from the text of the patent and traced before it was taken.
