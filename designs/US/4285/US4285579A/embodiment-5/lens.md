# Symmetric copying lens with four lenses, F/5

- lens: US4285579A/embodiment-5
- source: US4285579A
- example: Embodiment 5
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

- Object at a distance of 1.9256 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 0.2.
- Field: object heights up to 0.6498.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.29321 | 0.0414 | 1.691 / 54.8 |  |
| 2 | -1.03458 | 0.0176 | air |  |
| 3 | -0.47557 | 0.0107 | 1.56732 / 42.8 |  |
| 4 | 0.36869 | 0.01425 | air |  |
| 5 | infinity | 0.01425 | air | diaphragm, stop |
| 6 | -0.36869 | 0.0107 | 1.56732 / 42.8 |  |
| 7 | 0.47557 | 0.0176 | air |  |
| 8 | 1.03458 | 0.0414 | 1.691 / 54.8 |  |
| 9 | -0.29321 | 1.925581 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 |  | 0.004 | printed | text |
| lens_1 | focal length of the first lens |  | 0.335 |  | 0.00134 | printed | table |
| lens_2 | focal length of the second lens |  | -0.364 |  | 0.00146 | printed | table |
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
