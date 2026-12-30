# Endoscope objective, 3 elements, 1 mm, f/4.724

- lens: US5619380A/embodiment-20
- source: US5619380A
- example: Embodiment 20, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.724
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only
three lens elements, the last two cemented, with the stop between the negative front lens and the
positive rear group, and sees 110 degrees at f/4.724. Surface 6 is aspheric. All lengths are scaled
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
- Half field: 55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1865 | 1.72916 / 54.68 | element 1 |
| 2 | 0.8865 | 0.104 | air |  |
| 3 | infinity | 0.0331 | air | stop |
| 4 | 3.5253 | 0.266 | 1.80518 / 25.43 | element 2 |
| 5 | 0.8933 | 0.4237 | 1.66524 / 55.1 | element 3 |
| 6 | -0.526 | 1.387901 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 3.2363E-01 | -1.4738E+00 | 1.0795E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 20 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints P = 1 + K. It also prints the terms of the same surface as a deviation from a
  sphere (E', F', G'), and these agree with the terms used here.
- The patent prints an image height of 0.8787 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
