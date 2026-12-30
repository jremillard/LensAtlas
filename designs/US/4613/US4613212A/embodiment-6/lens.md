# Laser disc lens, 1 aspheric glass element, NA 0.5

- lens: US4613212A/embodiment-6
- source: US4613212A
- example: Embodiment 6
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.5
- wavelength_um: 0.78
- reading: AI

## Description

A single glass lens for reading optical discs, by Konishiroku (Konica). Only the front surface is
aspheric. The high index keeps it thin and leaves more than 0.45 of the focal length between lens
and disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed; the cover glass is given at 780 nm. The Abbe number is for the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.
- Field: not given in the text.
- Image plane: the back of the cover glass. The last thickness is what is left to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.74344 | 0.2222 | 1.82496 / 23.8 | element 1, asphere |
| 2 | 6.50724 | 0.6884 | air |  |
| 3 | infinity | 0.2667 | 1.51072 | cover glass |
| 4 | infinity | -4.96008e-05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.522808 | 1.70286E-02 | -2.00054E-03 | -8.76135E-03 | -1.85863E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table of embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspherical terms A1 to A4 of the patent are given with their powers, here 4, 6, 8 and 10.
- The working distance and a cover glass with index 1.51072 at 780 nm are printed. The focus falls
  on the back of the glass to 0.0001 of the focal length.
- A3 is printed -8.76135D-03 in the description and -9.76135D-03 in claim 8. The description is
  right: with it the light comes to a point more closely.
- The table was read by an AI from the text of the patent and traced before it was taken.
