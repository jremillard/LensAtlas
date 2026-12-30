# Endoscope objective, 3 elements, 1 mm, f/4.025

- lens: US5619380A/embodiment-16
- source: US5619380A
- example: Embodiment 16, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.999
- f_number: 4.025
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only
three lens elements, the last two cemented, with the stop between the negative front lens and the
positive rear group, and sees 140 degrees at f/4.025. Surface 2 is aspheric. All lengths are scaled
to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2106 | 1.51633 / 64.15 | element 1 |
| 2 | 2.3331 | 0.1489 | air | asphere |
| 3 | infinity | 0.0333 | air | stop |
| 4 | infinity | 0.0782 | 1.80518 / 25.43 | element 2 |
| 5 | 0.7599 | 0.4468 | 1.816 / 46.62 | element 3 |
| 6 | -0.7442 | 1.100112 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.1919E+00 | -1.5432E+01 | 1.0528E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.999 | mm | 0.004 | printed | Embodiment 16 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints P = 1 + K. It also prints the terms of the same surface as a deviation from a
  sphere (E', F', G'), and these agree with the terms used here.
- The patent prints an image height of 0.9926 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
