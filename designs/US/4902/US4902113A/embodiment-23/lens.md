# Collimator and aspheric objective for optical discs, embodiment 23

- lens: US4902113A/embodiment-23
- source: US4902113A
- example: Embodiment 23, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.18177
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

- Object at a distance of 19.2 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0835.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -199.5935 | 2 | 1.82484 |  |
| 2 | -15.3064 | 5 | air |  |
| 3 | 2.4103 | 1.6 | 1.56940 | asphere |
| 4 | -12.6998 | 2.023 | air | asphere |
| 5 | infinity | 1.2 | 1.55322 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.9075 | 2.5544E-03 | 2.6296E-05 | -2.1224E-06 |
| 4 | -28.7044 | 3.9632E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the back face of the disc |  | 0 | mm | 0.012 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths: collimator 20, objective 3.7 mm. The table gives the same (within 0.02 %).
- Image: on the back face of the disc plate.
- Object: the laser diode, at the printed distance d0.
- Aperture: half the printed diameter a of the light beam divided by the focal length of the
  collimator.
- In the formula of the patent the number P is 1 plus the conic constant; the conic constants here
  are P minus 1.
- Stop: not given in the text. The front face of the objective is a choice.
- Thickness 3: missing in the table. Embodiments 7 and 24 have the same objective, with 1.6 mm. With
  it the focal length and the image fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
