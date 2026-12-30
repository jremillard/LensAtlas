# Camera lens with a long-focus front part, 3 elements, f 1.47 times the rear lens

- lens: US4496223A/example-3
- source: US4496223A
- example: Example 3, table V
- type: photographic lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 12
- wavelength_um: 0.5876
- reading: AI

## Description

The long-focus setting of an instant camera, by Polaroid. A single plastic lens takes ordinary
pictures. A flat front part of 2 lenses slides in front of it and makes the focal length 1.47 times
longer. The film stays where it is.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at a distance of 17.21 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/12 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2196 | 0.085 | 1.4917 / 57.2 | acrylic |
| 2 | 1.6069 | 0.1221 | air | asphere |
| 3 | 1.3324 | 0.01 | 1.592 / 30.8 | polystyrene, asphere |
| 4 | 0.1668 | 0.04 | air |  |
| 5 | 0.1824 | 0.0306 | 1.4917 / 57.2 | rear lens, acrylic |
| 6 | 0.2739 | 0.9981278 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.52E+00 | -5.07E+01 | 9.64E-01 | 6.58E-03 | 0 |
| 3 | 0 | -8.65E+00 | -5.91E+01 | -1.37E+01 | -1.16E-01 | 0 |
| 6 | 0 | 5.17E+00 | 1.51E+02 | -9E+04 | 8.38E+06 | -2.96E+08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | unit: focal length of the rear lens | 1.4703 | mm | 0.006 | printed | magnification of example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed as 17.21 focal lengths of the rear lens. The space in front of the
  middle negative lens changes for focusing.
- The stop and the shutter lie behind the rear lens; the distance is not printed.
- The rear lens alone covers a field of 57.38 degrees at f/12.
- The table was read by an AI from the text of the patent and traced before it was taken.
