# Endoscope objective, 2 elements, 1 mm, f/4.619

- lens: US6134056A/embodiment-5
- source: US6134056A
- example: Embodiment 5 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.619
- half_field_deg: 66.25
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/4.619,
with a half field of 66.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 6.015 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2406 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.0596 | 1.883 / 40.76 | element 1, stop |
| 3 | -1.3463 | 0.0629 | air |  |
| 4 | 2.4601 | 0.3765 | 1.883 / 40.76 | element 2 |
| 5 | infinity | 0.1203 | air |  |
| 6 | infinity | 0.9623 | 1.514 / 75 |  |
| 7 | infinity | 0.2689 | 1.52287 / 59.89 |  |
| 8 | infinity | -2.49322e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 66.25 deg | 0.988 | mm | 0.0198 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
