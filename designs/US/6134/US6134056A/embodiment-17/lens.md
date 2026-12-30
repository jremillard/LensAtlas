# Endoscope objective, 2 elements, 1 mm, f/3.846

- lens: US6134056A/embodiment-17
- source: US6134056A
- example: Embodiment 17 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.846
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/3.846,
with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 12.85 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2856 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.0714 | air |  |
| 3 | -1.1205 | 0.0014 | air | stop |
| 4 | -1.1205 | 0.6819 | 1.514 / 75 | element 1 |
| 5 | -0.6343 | 0.0714 | air |  |
| 6 | 1.2501 | 0.768 | 1.514 / 75 | element 2 |
| 7 | infinity | 0.068 | air |  |
| 8 | infinity | 1.021 | 1.51633 / 64.15 |  |
| 9 | infinity | 8.34756e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 17 in text.md |
| ih | image height of the chief ray, magnitude | 50 deg | 0.757 | mm | 0.0151 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints 9.0714 for the space behind surface 5; it is 0.0714 (D23/f = 0.071
  below the table, and only this gives the printed focal length of 1 and the image height).
- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
