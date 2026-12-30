# Autofocus lamp lens, 1 element and lamp package, 18.7 mm

- lens: US5239335A/example-2
- source: US5239335A
- example: Numerical data example 2 in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.027
- wavelength_um: 0.88
- reading: AI

## Description

The lens of a camera by Canon that throws the light of infrared diodes on the subject for autofocus.
The focal length of the front lens is 18.7 mm. The diodes sit in a block of plastic with a curved
front, which is part of the system.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of the infrared light. The wavelength is not in the table; 880 nm is
  written here.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic term as P, 1 for a sphere. K here is P - 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.37 | 7.6 | 1.48421 | element 1, asphere |
| 2 | -54.36 | 10.21 | air |  |
| 3 | 2.25 | 3.2 | 1.48421 | package of the lamps, element 2 |
| 4 | infinity | -0.0006193712 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.9072 | 1.9215E-05 | 1.157E-08 | -8.9048E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_lens | focal length of the front lens | surfaces 1 and 2 | 18.7 | mm | 0.0748 | printed | Numerical data example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light is drawn from the subject to the lamps, as in the patent. The lamps are on surface 4, where
  the paraxial focus lies.
- The focal length in the head is that of the whole system, measured in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
