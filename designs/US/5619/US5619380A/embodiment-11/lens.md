# Endoscope objective, 2 elements, 1 mm, f/4.205

- lens: US5619380A/embodiment-11
- source: US5619380A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.205
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only two
lens elements with the stop between the negative front lens and the positive rear group, and sees
100 degrees at f/4.205. Surface 4 is aspheric. All lengths are scaled to a focal length of 1.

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
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1893 | 1.51633 / 64.15 | element 1 |
| 2 | 1.402 | 0.2561 | air |  |
| 3 | infinity | 0.0137 | air | stop |
| 4 | -2.0773 | 0.4722 | 1.56384 / 60.69 | element 2, asphere |
| 5 | -0.4401 | 1.301075 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.6629E+00 | -6.0289E+01 | 1.0021E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 11 in text.md |
| f_element1 | focal length of element 1 in air |  | -2.715 | mm | 0.0109 | printed | Embodiment 11 in text.md |
| f_element2 | focal length of element 2 in air |  | 0.897 | mm | 0.00359 | printed | Embodiment 11 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints P = 1 + K. It also prints the terms of the same surface as a deviation from a
  sphere (E', F', G'), and these agree with the terms used here.
- The patent prints an image height of 0.815 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
