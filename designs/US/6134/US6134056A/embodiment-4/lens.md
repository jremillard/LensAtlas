# Endoscope objective, 2 elements, 1 mm, f/3.313

- lens: US6134056A/embodiment-4
- source: US6134056A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.313
- half_field_deg: 53.75
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/3.313,
with a half field of 53.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.686 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2316 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.6944 | 1.514 / 75 | element 1, stop |
| 3 | -0.6949 | 0.1452 | air |  |
| 4 | 1.7627 | 0.5791 | 1.514 / 75 | element 2 |
| 5 | infinity | 0.9432 | 1.497 / 81.54 |  |
| 6 | infinity | 1.918e-06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 53.75 deg | 0.888 | mm | 0.0178 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
