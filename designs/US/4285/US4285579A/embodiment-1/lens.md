# Symmetric copying lens with four lenses, F/5, f = 280 mm

- lens: US4285579A/embodiment-1
- source: US4285579A
- example: Embodiment 1
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.0
- half_field_deg: 15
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

- Object at a distance of 534.4462 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 56.
- Field: object heights up to 150.0515.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.7348 | 15.232 | 1.6935 / 53.2 |  |
| 2 | -269.724 | 5.824 | air |  |
| 3 | -131.4096 | 3.752 | 1.58144 / 40.7 |  |
| 4 | 117.096 | 3.864 | air |  |
| 5 | infinity | 3.864 | air | diaphragm, stop |
| 6 | -117.096 | 3.752 | 1.58144 / 40.7 |  |
| 7 | 131.4096 | 5.824 | air |  |
| 8 | 269.724 | 15.232 | 1.6935 / 53.2 |  |
| 9 | -88.7348 | 534.4461 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 280 | mm | 1.12 | printed | text |
| lens_1 | focal length of the first lens |  | 98 | mm | 0.392 | printed | table |
| lens_2 | focal length of the second lens |  | -105.84 | mm | 0.423 | printed | table |
| magnification | magnification |  | -1 |  | 0.004 | printed | text, symmetric lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. The lens is symmetric, so the magnification -1 is used here,
  and the object distance is calculated from it.
- Aperture and field: the text gives an F-number of 5 and half angles of 15 to 18 degrees for all
  embodiments, 15 degrees for this one.
- The table is for the focal length 1. It is multiplied by 280 mm, the focal length of the plots.
- The table was read by an AI from the text of the patent and traced before it was taken.
