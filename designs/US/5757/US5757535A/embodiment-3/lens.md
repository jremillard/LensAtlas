# Collimator lens with a bent wave at the edge, focal length 50 mm, beam from the side

- lens: US5757535A/embodiment-3
- source: US5757535A
- example: third embodiment, in text.md
- type: collimator, laser printer
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.78
- reading: AI

## Description

A plano-convex collimator lens by Fuji Xerox for a laser printer whose polygon mirror is smaller
than the beam. Its asphere bends the wave at the edge of the beam a little. In this printer the beam
comes to the polygon mirror from the side.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength, which the patent does not print. 780 nm is a guess.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 16.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.12027 | 4 | 1.582525 | element 1, asphere |
| 2 | infinity | 47.46213 | air | to the laser diode |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.282272 | -1.49855E-06 | -1.0899E-08 | 1.44436E-10 | -6.76408E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| length | length from the first to the last surface |  | 4 | mm | 0.01 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The shape is changed on purpose: the edge of the beam gets a wave error of about 0.4
  waves, measured from the focus of the middle. That makes the side lobes of the spot weaker and equal on both sides at the end of the scan line.
- The patent has the laser on the flat side. Here the lens is turned round and parallel light comes
  from the left, so radius and terms have the other sign.
- The distance of the laser is not printed. The last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
