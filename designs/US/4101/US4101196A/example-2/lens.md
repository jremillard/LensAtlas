# Endoscope objective, 1 lens and 1 gradient rod

- lens: US4101196A/example-2
- source: US4101196A
- example: Example II
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope, by Olympus: a flat-hollow lens and a rod of gradient
glass. The lens widens the field and flattens the picture; the rod does the focusing with flat end
faces. The picture falls on a bundle of glass fibers.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- Index of the rod: n(r) = N0 + N1 r², where r is the distance from the axis. It does not change
  along the axis. The patent writes n = n0 (1 - α r² / 2), so N1 = -n0 α / 2.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.37 | 1.69895 / 30.12 | element 1 |
| 2 | 2.53 | 0.2 | air |  |
| 3 | infinity | 2.7 | gradient | element 2 |
| 4 | infinity | 0.2927 | air |  |

Materials are index / Abbe number, and gradient glass (the table below).

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.63 | -2.7547E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of example II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length and image distance: traced through the gradient near the axis. The focal length comes
  out at 1.0003.
- The patent also prints β = 0.3 and measures the plots for it. No object distance is printed, so
  the lens is given here for an object far away.
- The color of the rod: the patent gives the value μ = 60.6, used like an Abbe number.
- Stop: the text puts it on the entrance face of the gradient rod. The rod is a quarter period
  long (2.7), so the chief rays then leave it parallel to the axis, as the text says for the fiber
  bundle behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
