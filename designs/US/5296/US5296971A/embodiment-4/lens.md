# Endoscope objective, 4 elements, 1 mm, f/3.589

- lens: US5296971A/embodiment-4
- source: US5296971A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.589
- half_field_deg: 73.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/3.589,
with a half field of 73.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3759 | 1.883 / 40.78 | element 1 |
| 2 | 0.7565 | 0.6963 | air |  |
| 3 | 3.1861 | 1.4636 | 1.72916 / 54.68 | element 2 |
| 4 | -1.5518 | 0.0989 | air |  |
| 5 | infinity | 0.3956 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0297 | air |  |
| 7 | infinity | 0.6133 | 1.52 / 74 |  |
| 8 | infinity | 0.0989 | air |  |
| 9 | 2.3827 | 1.0394 | 1.6968 / 55.52 | element 3 |
| 10 | -0.9814 | 0.2603 | 1.84666 / 23.78 | element 4 |
| 11 | -5.395 | 0.0989 | air |  |
| 12 | infinity | 0.3956 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.4303 | air |  |
| 14 | infinity | 0.9891 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.07697703 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the second lens (surface 3) is missing in the text of the patent. 1.4636 is
  calculated: it gives the printed focal length of 1, and the image height then agrees too.
- The patent prints IH = 1.0147 for the height of the image at 73.5 degrees. The calculated height
  is 0.9919 for an object at infinity and 1.0203 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
