# Endoscope objective, 6 elements, 1 mm, f/2

- lens: US4902115A/embodiment-1
- source: US4902115A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 14.8 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7225 | 0.432 | 1.58913 / 60.97 | element 1 |
| 2 | 0.5756 | 0.432 | air |  |
| 3 | infinity | 0.5076 | air |  |
| 4 | infinity | 0.0648 | air |  |
| 5 | -3.1771 | 0.8531 | 1.6968 / 55.52 | element 2 |
| 6 | -1.3413 | 0.0972 | air |  |
| 7 | 11.6436 | 0.7991 | 1.6968 / 55.52 | element 3 |
| 8 | -3.216 | 0.0972 | air |  |
| 9 | 3.1382 | 1.5011 | 1.618 / 63.38 | element 4 |
| 10 | -1.689 | 0.378 | 1.84666 / 23.9 | element 5 |
| 11 | 4.4406 | 0.2592 | air |  |
| 12 | 1.7397 | 1.3391 | 1.51633 / 64.15 | element 6 |
| 13 | infinity | -0.00216226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable stop stands directly in front of the lens with the two-part concave surface 5. The
  table prints an image side aperture of 0.25 (open) to 0.10, that is F/2 to F/5, the object at 14.8
  and the front focal length 0.711. The image lies on the rear face of the last lens. For near
  objects (5.4) the middle of surface 5 has the radius -3.6828 and the focal length is 0.985.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
