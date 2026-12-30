# Symmetric copying lens with four lenses, F/5, f = 204 mm

- lens: US4285579A/embodiment-2
- source: US4285579A
- example: Embodiment 2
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

- Object at a distance of 388.7442 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 40.8.
- Field: object heights up to 132.5672.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.0299 | 11.628 | 1.6935 / 53.2 |  |
| 2 | -193.696 | 3.978 | air |  |
| 3 | -98.8849 | 2.9988 | 1.58144 / 40.7 |  |
| 4 | 91.0962 | 3.4578 | air |  |
| 5 | infinity | 3.4578 | air | diaphragm, stop |
| 6 | -91.0962 | 2.9988 | 1.58144 / 40.7 |  |
| 7 | 98.8849 | 3.978 | air |  |
| 8 | 193.696 | 11.628 | 1.6935 / 53.2 |  |
| 9 | -68.0299 | 388.7438 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 204 | mm | 0.816 | printed | text |
| lens_1 | focal length of the first lens |  | 74.052 | mm | 0.296 | printed | table |
| lens_2 | focal length of the second lens |  | -80.988 | mm | 0.324 | printed | table |
| magnification | magnification |  | -1 |  | 0.004 | printed | text, symmetric lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. The lens is symmetric, so the magnification -1 is used here,
  and the object distance is calculated from it.
- Aperture and field: the text gives an F-number of 5 and half angles of 15 to 18 degrees for all
  embodiments, 18 degrees for this one.
- The table is for the focal length 1. It is multiplied by 204 mm, the focal length of the plots.
- The table was read by an AI from the text of the patent and traced before it was taken.
