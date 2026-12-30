# Endoscope objective, 8 elements, 1 mm, f/4.89

- lens: US5050974A/embodiment-8
- source: US5050974A
- example: Embodiment 8 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.89
- half_field_deg: 56.8
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/4.89, with a half
field of 56.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2885 | 1.883 / 40.78 | element 1 |
| 2 | 0.4627 | 0.3789 | air |  |
| 3 | -1.5369 | 0.4039 | 1.76182 / 26.55 | element 2 |
| 4 | -0.6422 | 0.0577 | 1.60729 / 49.19 | element 3 |
| 5 | -1.3542 | 0.0577 | air |  |
| 6 | infinity | 0.2308 | air | stop |
| 7 | -11.553 | 0.2597 | 1.72916 / 54.68 | element 4 |
| 8 | -1.0497 | 0.0769 | air |  |
| 9 | 6.3392 | 0.2613 | 1.51633 / 64.15 | element 5 |
| 10 | -3.2683 | 0.0577 | air |  |
| 11 | infinity | 0.4616 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.4039 | 1.52 / 74 |  |
| 13 | infinity | 0.0577 | air |  |
| 14 | -18.4805 | 0.258 | 1.84666 / 23.78 | element 6 |
| 15 | 0.7943 | 0.8656 | 1.51633 / 64.15 | element 7 |
| 16 | 14.3791 | 0.4365 | air |  |
| 17 | 2.263 | 0.4616 | 1.883 / 40.78 | element 8 |
| 18 | infinity | 0.8656 | 1.54814 / 45.78 |  |
| 19 | infinity | 0.03870872 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 8 in text.md |
| ih | image height of the chief ray, magnitude | 56.8 deg | 0.9519 | mm | 0.019 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
