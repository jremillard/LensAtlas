# Plano-aspheric collimator lens for a laser printer, focal length 12.5 mm, beam 5.4 mm

- lens: US5757535A/conventional-2
- source: US5757535A
- example: conventional collimator lens of the second embodiment, in text.md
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
than the beam. This is the usual shape, which makes a flat wave.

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
| 1 | -0.201409 | -8.4472E-05 | -8.70596E-07 | -7.08263E-09 | -6.28978E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| wave | wave error on the axis | beam of the printed width | 0 | waves | 0.02 | printed | text on FIG. 2: a flat wave |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focus on the axis is as good as perfect: path difference 0.009 waves over the whole beam.
- The patent has the laser on the flat side. Here the lens is turned round and parallel light comes
  from the left, so radius and terms have the other sign.
- The distance of the laser is not printed. The last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
