# Endoscope objective, 5 elements, 1 mm, f/12

- lens: US4986642A/embodiment-5
- source: US4986642A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 12
- half_field_deg: 39.95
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1301 | 1.883 / 40.78 | element 1 |
| 2 | 0.5568 | 0.6251 | air |  |
| 3 | 9.0785 | 0.7785 | 1.60342 / 38.01 | element 2 |
| 4 | -1.0737 | 0.1162 | air |  |
| 5 | infinity | 0.746 | 1.51633 / 64.15 | plane-parallel plate |
| 6 | infinity | 0.1162 | air | stop |
| 7 | 1.4999 | 0.5461 | 1.51633 / 64.15 | element 3 |
| 8 | -0.9017 | 0.2324 | air |  |
| 9 | -0.6921 | 0.1487 | 1.84666 / 23.78 | element 4 |
| 10 | infinity | 0.1859 | 1.883 / 40.78 | element 5 |
| 11 | -1.7704 | 0.1162 | air |  |
| 12 | infinity | 0.8134 | 1.54869 / 45.55 | prism or filter plate |
| 13 | infinity | 1.7936 | 1.68893 / 31.08 | prism or filter plate |
| 14 | infinity | 0.0005 | air |  |
| 15 | infinity | 0.2515 | 1.68893 / 31.08 | prism or filter plate |
| 16 | infinity | 0.0004 | air |  |
| 17 | infinity | 0.1162 | 1.51633 / 64.15 | prism or filter plate |
| 18 | infinity | -0.1851629 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The index of the last plate is printed as 0.51633; 1.51633 is used, the glass that belongs to the
  Abbe number 64.15. It is a plane plate at the very end and changes nothing but the place of the
  picture.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.19
  in front of it (paraxial).
- The patent prints an image height of 0.839.
- The table was read by an AI from the text of the patent and traced before it was taken.
