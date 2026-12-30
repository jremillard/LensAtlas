# Endoscope objective, 2 elements, 0.646 mm, f/4.09

- lens: US6256155B1/embodiment-28
- source: US6256155B1
- example: Embodiment 28 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.646
- f_number: 4.09
- half_field_deg: 50.1
- magnification: -0.05974
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for endoscopes by Olympus Optical Co., Ltd. from the patent "Objective optical system".
It has 2 elements with spherical surfaces only and a block of glass, which stands for the prism that
turns the direction of view. The focal length is 0.646 mm at f/4.09, with a half field of 50.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.1 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 0.9748 | 0.6682 | air |  |
| 3 | infinity | 4.039 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | infinity | 0.05 | air | stop |
| 6 | 2.4323 | 0.6869 | 1.883 / 40.76 | element 2 |
| 7 | -2.9398 | 0.1 | air |  |
| 8 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 9 | infinity | 0.03 | air |  |
| 10 | infinity | 0.4 | 1.514 / 75 |  |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.7739 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.0515425 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.646 | mm | 0.00258 | printed | Embodiment 28 in text.md |
| ih | image height of the chief ray, magnitude | 50.1 deg | 0.5 | mm | 0.011 | printed | table of Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance, 10 mm, is printed. The magnification and the last thickness are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
