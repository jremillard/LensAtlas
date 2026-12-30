# Endoscope objective, 6 elements, 1 mm, f/4.14

- lens: US4986642A/embodiment-2
- source: US4986642A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.14
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Olympus for the tip of an endoscope with a video sensor. Behind it the light is
turned by prisms, drawn here as one straight block of glass, so that the sensor can lie along the
tip and the tip stays thin. The stop stands behind the last lens. All lengths are scaled to a focal
length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.38 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.82.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1916 | 1.883 / 40.78 | element 1 |
| 2 | 0.8922 | 0.7185 | air |  |
| 3 | infinity | 0.479 | 1.53172 / 48.9 | plane-parallel plate |
| 4 | infinity | 0.1311 | air |  |
| 5 | 4.2672 | 0.8033 | 1.5927 / 35.29 | element 2 |
| 6 | -1.0861 | 0.1437 | 1.53113 / 62.44 | element 3 |
| 7 | -1.7294 | 0.3832 | air |  |
| 8 | -2.0397 | 0.2277 | 1.53113 / 62.44 | element 4 |
| 9 | 2.8566 | 0.6946 | air |  |
| 10 | 2.9876 | 0.4431 | 1.6223 / 53.2 | element 5 |
| 11 | -0.6606 | 0.1437 | 1.80518 / 25.43 | element 6 |
| 12 | -1.2579 | 0.1214 | air |  |
| 13 | infinity | 0.1198 | 1.51633 / 64.15 | stop, prism or filter plate |
| 14 | infinity | 4.5503 | 1.8061 / 40.95 | prism or filter plate |
| 15 | infinity | 0.6991345 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0101 | printed | Embodiment 2 in text.md |
| f_g1 | focal length of surfaces 1 to 2 |  | -1.01 | mm | 0.01 | printed | Embodiment 2 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.82.
- Printed in addition: the distance from the last lens to the image, 3.4228 (glass counted as air),
  calculated 3.419.
- The table was read by an AI from the text of the patent and traced before it was taken.
