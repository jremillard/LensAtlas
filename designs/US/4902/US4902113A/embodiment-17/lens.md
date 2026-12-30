# Collimator and aspheric objective for optical discs, embodiment 17

- lens: US4902113A/embodiment-17
- source: US4902113A
- example: Embodiment 17, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.1623
- wavelength_um: 0.78
- reading: AI

## Description

A pickup system by Olympus for optical discs with only two lenses. A simple lens makes the light of
a laser diode parallel, and an aspheric lens focuses it through the clear cover of the disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.08182.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.67496 |  |
| 2 | -14.8491 | 5 | air |  |
| 3 | 2.8285 | 2 | 1.78569 | asphere |
| 4 | infinity | 1.635 | air |  |
| 5 | infinity | 1.25 | 1.48860 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.363 | -9.0314E-04 | -1.082E-04 | -8.7636E-06 | -7.2049E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the back face of the disc |  | 0 | mm | 0.012 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths: collimator 22, objective 3.6 mm. The table gives the same (within 0.02 %).
- Image: on the back face of the disc plate.
- Object: the laser diode, at the printed distance d0.
- Aperture: half the printed diameter a of the light beam divided by the focal length of the
  collimator.
- In the formula of the patent the number P is 1 plus the conic constant; the conic constants here
  are P minus 1.
- Stop: not given in the text. The front face of the objective is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
