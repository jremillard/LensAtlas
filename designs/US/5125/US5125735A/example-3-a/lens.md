# Middle part of a receiving lens for a three-point autofocus

- lens: US5125735A/example-3-a
- source: US5125735A
- example: Numerical example 3, portion A, in text.md
- type: other lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.88
- reading: AI

## Description

One part of a small plastic lens that catches infrared light spots for the autofocus of a camera, by
Canon. The front has three aspheric faces side by side, one for each measured point; the back is one
common sphere. This is the face in the middle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that at 880 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: not given. Use 0.4. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.798 | 1.5233 | asphere |
| 2 | -33.393 | 0.4800644 | air |  |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.483E-01 | -3.796E-01 | 8.623E+00 | -2.615E+01 | -7.797E+00 | 1.356E+02 | 2.181E+01 | -3.826E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Numerical example 3, portion A, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths of the patent are scaled to a focal length of 1. mm are used here.
- The axes of the two parts are 0.126 apart. The other part has its own file.
- The osculating sphere is flat; the term with r^2 bends the face.
- The table was read by an AI from the text of the patent and traced before it was taken.
