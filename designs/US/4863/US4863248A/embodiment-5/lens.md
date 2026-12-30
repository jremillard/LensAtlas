# Laser collimator with one aspheric surface, NA 0.153

- lens: US4863248A/embodiment-5
- source: US4863248A
- example: Embodiment 5
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.6
- numerical_aperture: 0.153
- wavelength_um: 0.78
- reading: AI

## Description

A single glass lens that makes the light of a laser diode parallel, for laser printers and disc
drives. One face is aspheric, the other flat. The parallel light comes first here, so the laser is
on the right. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.9976.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.337 | 2.7 | 1.78251 | asphere |
| 2 | infinity | 18.08503 | air |  |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.3959E-05 | 1.4949E-08 | -1.6571E-08 | 8.1259E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.6 | mm | 0.0784 | printed | data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
