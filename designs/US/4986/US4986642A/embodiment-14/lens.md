# Endoscope objective, 7 elements, 1 mm, f/5

- lens: US4986642A/embodiment-14
- source: US4986642A
- example: Embodiment 14, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 43.6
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
- Half field: 43.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1846 | 1.883 / 40.78 | element 1 |
| 2 | 0.7814 | 1.1864 | air |  |
| 3 | 10.8176 | 0.3725 | 1.7859 / 44.18 | element 2 |
| 4 | 1.2548 | 0.9228 | 1.64769 / 33.8 | element 3 |
| 5 | -1.6224 | 0.1318 | air |  |
| 6 | infinity | 0.2636 | 1.51633 / 64.15 | stop, plane-parallel plate |
| 7 | infinity | 0.3427 | air |  |
| 8 | 4.0013 | 0.3691 | 1.53256 / 45.91 | element 4 |
| 9 | -0.9441 | 0.1318 | 1.84666 / 23.78 | element 5 |
| 10 | -1.5897 | 0.0264 | air |  |
| 11 | 1.8567 | 0.4214 | 1.72916 / 54.68 | element 6 |
| 12 | -1.5819 | 0.132 | 1.72825 / 28.46 | element 7 |
| 13 | 1.2837 | 0.4746 | air |  |
| 14 | infinity | 0.9228 | 1.54869 / 45.55 | prism or filter plate |
| 15 | infinity | 2.0348 | 1.6968 / 55.52 | prism or filter plate |
| 16 | infinity | 0.0005 | air |  |
| 17 | infinity | 0.2853 | 1.6968 / 55.52 | prism or filter plate |
| 18 | infinity | 0.0004 | air |  |
| 19 | infinity | 0.1318 | 1.51633 / 64.15 | prism or filter plate |
| 20 | infinity | -0.1758916 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 14 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- r9 is printed as -0.9941; -0.9441 is used. With it the focal length comes out as 1.000 instead of
  0.944, and the adapter of FIG. 26, which is nearly the same lens, has -0.943 there.
- The table prints line 13 twice.
- The last printed surface is the back of the last plate. The picture of a distant object lies 0.18
  in front of it (paraxial).
- The patent prints an image height of 0.952.
- The table was read by an AI from the text of the patent and traced before it was taken.
