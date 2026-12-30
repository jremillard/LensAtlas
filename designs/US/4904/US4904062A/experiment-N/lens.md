# Laser diode collimator, meniscus with one ellipsoid

- lens: US4904062A/experiment-N
- source: US4904062A
- example: Experiment N
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.0
- numerical_aperture: 0.32156
- wavelength_um: 0.78
- reading: AI

## Description

A single glass lens that makes the light of a laser diode parallel, for optical memories. It is a
meniscus: the side of the laser is a hollow sphere, the other side a pure ellipsoid. Because only
one face is aspheric, small errors of centering matter less. From Alps Electric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.22081 | 2 | 1.897 | patent surface 2, asphere |
| 2 | 10 | 5.429346 | air | patent surface 1 |

Materials are the index alone.

| surface | K |
|---|---|
| 1 | -0.302123 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.028 | printed | data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the laser. The order is turned round here, so that the parallel
  light comes first; the remarks have the surface numbers of the patent.
- The patent prints the numerical aperture for the beam of 4.4 mm.
- The wavelength of the index is not printed; 0.78 um, the usual laser of disc drives, is assumed.
- The table was read by an AI from the text of the patent and traced before it was taken.
