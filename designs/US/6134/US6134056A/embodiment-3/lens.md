# Endoscope objective, 2 elements, 1 mm, f/4.739

- lens: US6134056A/embodiment-3
- source: US6134056A
- example: Embodiment 3 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.739
- half_field_deg: 66.45
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/4.739,
with a half field of 66.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9.062 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2416 | air |  |
| 2 | infinity | 0.0181 | air |  |
| 3 | infinity | 0.9666 | 1.514 / 75 | element 1, stop |
| 4 | -0.8271 | 0.0604 | air |  |
| 5 | 2.245 | 0.6041 | 1.883 / 40.76 | element 2 |
| 6 | infinity | 0.1812 | air |  |
| 7 | infinity | 0.6041 | 1.51633 / 64.15 |  |
| 8 | infinity | 0.2655 | 1.52287 / 59.89 |  |
| 9 | infinity | -0.0009852761 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 66.45 deg | 0.993 | mm | 0.0199 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
