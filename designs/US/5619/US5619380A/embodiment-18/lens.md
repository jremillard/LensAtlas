# Endoscope objective, 3 elements, 1 mm, f/4.68

- lens: US5619380A/embodiment-18
- source: US5619380A
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.68
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only
three lens elements, the last two cemented, with the stop between the negative front lens and the
positive rear group, and sees 110 degrees at f/4.68. Surface 4 is aspheric. All lengths are scaled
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
| 1 | infinity | 0.1799 | 1.72916 / 54.68 | element 1 |
| 2 | 1.2535 | 0.0608 | air |  |
| 3 | infinity | 0.1109 | air | stop |
| 4 | infinity | 0.152 | 1.84666 / 23.88 | element 2, asphere |
| 5 | 0.8776 | 0.4203 | 1.816 / 46.62 | element 3 |
| 6 | -0.6499 | 1.291678 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -7.9869E-01 | 8.4299E+00 | -4.3452E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 18 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The space d3 is printed as -0.1109; 0.1109 is used. With it the printed focal length follows, with
  the minus sign it would be 1.189.
- The patent prints P = 1 + K. It also prints the terms of the same surface as a deviation from a
  sphere (E', F', G'), and these agree with the terms used here.
- The patent prints an image height of 0.8476 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
