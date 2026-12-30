# Endoscope objective, 2 elements, 1 mm, f/2.847

- lens: US5619380A/embodiment-8
- source: US5619380A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.847
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only two
lens elements with the stop between the negative front lens and the positive rear group, and sees
120 degrees at f/2.847. Surface 5 is aspheric. All lengths are scaled to a focal length of 1. An
infrared filter and a filter against the light of a YAG laser can stand behind it.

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
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7252 | 0.6107 | 1.51633 / 64.15 | element 1 |
| 2 | 0.6376 | 0.9367 | air |  |
| 3 | infinity | 0.104 | air | stop |
| 4 | 2.0459 | 1.0279 | 1.56384 / 60.69 | element 2 |
| 5 | -0.8414 | 1.830402 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.9983 | -1.8736E-02 | 1.8167E-01 | 5.6209E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -1.449 | mm | 0.0058 | printed | Embodiment 8 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.213 | mm | 0.00485 | printed | Embodiment 8 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints P = 1 + K. It also prints the terms of the same surface as a deviation from a
  sphere (E', F', G'), and these agree with the terms used here.
- The patent prints an image height of 1.0496 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
