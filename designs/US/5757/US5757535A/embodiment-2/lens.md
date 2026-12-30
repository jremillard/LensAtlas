# Collimator lens with a bent wave at the edge, focal length 12.5 mm, for clean spots in a laser printer

- lens: US5757535A/embodiment-2
- source: US5757535A
- example: second embodiment, in text.md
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
than the beam. Its asphere bends the wave at the edge of the beam a little. This cures the uneven
side lobes of the spot at the end of the scan line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength, which the patent does not print. 780 nm is a guess.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 5.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.43476 | 2.8 | 1.675004 | element 1, asphere |
| 2 | infinity | 10.82423 | air | to the laser diode |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.322199 | -4.6433E-05 | -9.2533E-05 | 2.05321E-05 | -1.66449E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| length | length from the first to the last surface |  | 2.8 | mm | 0.01 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The shape is changed on purpose: the edge of the beam gets a wave error of about 1 waves. That
  makes the side lobes of the spot weaker and equal on both sides at the end of the scan line.
- The patent has the laser on the flat side. Here the lens is turned round and parallel light comes
  from the left, so radius and terms have the other sign.
- The distance of the laser is not printed. The last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
