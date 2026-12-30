# Symmetric copying lens with four lenses, F/5

- lens: US4285579A/embodiment-4
- source: US4285579A
- example: Embodiment 4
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

- Object at a distance of 1.9035 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 0.2.
- Field: object heights up to 0.6498.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.29039 | 0.0544 | 1.6485 / 53 |  |
| 2 | -0.76262 | 0.0233 | air |  |
| 3 | -0.4031 | 0.0051 | 1.58144 / 40.7 |  |
| 4 | 0.41535 | 0.01885 | air |  |
| 5 | infinity | 0.01885 | air | diaphragm, stop |
| 6 | -0.41535 | 0.0051 | 1.58144 / 40.7 |  |
| 7 | 0.4031 | 0.0233 | air |  |
| 8 | 0.76262 | 0.0544 | 1.6485 / 53 |  |
| 9 | -0.29039 | 1.903563 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 |  | 0.004 | printed | text |
| lens_1 | focal length of the first lens |  | 0.331 |  | 0.00132 | printed | table |
| lens_2 | focal length of the second lens |  | -0.351 |  | 0.0014 | printed | table |
| magnification | magnification |  | -1 |  | 0.004 | printed | text, symmetric lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. The lens is symmetric, so the magnification -1 is used here,
  and the object distance is calculated from it.
- Aperture and field: the text gives an F-number of 5 and half angles of 15 to 18 degrees for all
  embodiments; 18 degrees are used.
- The table is for the focal length 1. Mm are used here.
- The Abbe number of the outer lenses is printed as "53.", with a digit missing.
- The table was read by an AI from the text of the patent and traced before it was taken.
