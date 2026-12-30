# Symmetric copying lens with four lenses, F/5

- lens: US4285579A/embodiment-8
- source: US4285579A
- example: Embodiment 8
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.0
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon for a copying machine. Four single lenses stand in mirror order around the
diaphragm, so distortion and side color vanish at the magnification 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.9201 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 0.2.
- Field: object heights up to 0.6498.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.31041 | 0.0587 | 1.744 / 44.7 |  |
| 2 | -0.85931 | 0.0123 | air |  |
| 3 | -0.49107 | 0.0105 | 1.63636 / 35.4 |  |
| 4 | 0.37531 | 0.01515 | air |  |
| 5 | infinity | 0.01515 | air | diaphragm, stop |
| 6 | -0.37531 | 0.0105 | 1.63636 / 35.4 |  |
| 7 | 0.49107 | 0.0123 | air |  |
| 8 | 0.85931 | 0.0587 | 1.744 / 44.7 |  |
| 9 | -0.31041 | 1.920117 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 |  | 0.004 | printed | text |
| lens_1 | focal length of the first lens |  | 0.313 |  | 0.00125 | printed | table |
| lens_2 | focal length of the second lens |  | -0.333 |  | 0.00133 | printed | table |
| magnification | magnification |  | -1 |  | 0.004 | printed | text, symmetric lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. The lens is symmetric, so the magnification -1 is used here,
  and the object distance is calculated from it.
- Aperture and field: the text gives an F-number of 5 and half angles of 15 to 18 degrees for all
  embodiments; 18 degrees are used.
- The table is for the focal length 1. Mm are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
