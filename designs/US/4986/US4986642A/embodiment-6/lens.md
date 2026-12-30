# Endoscope objective, 5 elements, 1 mm, f/12

- lens: US4986642A/embodiment-6
- source: US4986642A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 12
- half_field_deg: 40.15
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for the tip of an endoscope with a video sensor. The light is turned by
prisms behind the lenses, drawn here as straight blocks of glass, so that the sensor can lie along
the tip and the tip stays thin. The stop stands in the middle of the lenses and not behind the front
lens, which keeps the picture free of strong distortion. All lengths are scaled to a focal length of
1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1307 | 1.883 / 40.78 | element 1 |
| 2 | 0.5594 | 0.2802 | air |  |
| 3 | infinity | 0.8872 | 1.883 / 40.78 | plane-parallel plate |
| 4 | infinity | 0.0934 | air |  |
| 5 | 10.8137 | 0.4179 | 1.60342 / 38.01 | element 2 |
| 6 | -1.0834 | 0.1167 | air |  |
| 7 | infinity | 0.7495 | 1.51633 / 64.15 | plane-parallel plate |
| 8 | infinity | 0.1167 | air | stop |
| 9 | 1.5069 | 0.5487 | 1.51633 / 64.15 | element 3 |
| 10 | -0.9059 | 0.2335 | air |  |
| 11 | -0.6953 | 0.1494 | 1.84666 / 23.78 | element 4 |
| 12 | infinity | 0.1868 | 1.883 / 40.78 | element 5 |
| 13 | -1.7787 | 0.1167 | air |  |
| 14 | infinity | 0.8172 | 1.54869 / 45.55 | prism or filter plate |
| 15 | infinity | 1.802 | 1.68893 / 31.08 | prism or filter plate |
| 16 | infinity | 0.0005 | air |  |
| 17 | infinity | 0.2526 | 1.68893 / 31.08 | prism or filter plate |
| 18 | infinity | 0.0004 | air |  |
| 19 | infinity | 0.1167 | 1.51633 / 64.15 | prism or filter plate |
| 20 | infinity | -0.1841236 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 6 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The index of the first lens is printed as 188300 without its point, and r10 as -0.09059. -0.9059
  is used: with it the printed focal length follows exactly, and embodiment 5 has -0.9017 at the
  same place.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.18
  in front of it (paraxial).
- The patent prints an image height of 0.843.
- The table was read by an AI from the text of the patent and traced before it was taken.
