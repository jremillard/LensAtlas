# Endoscope objective, 2 elements, 1 mm, f/3.823

- lens: US6134056A/embodiment-6
- source: US6134056A
- example: Embodiment 6 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.823
- half_field_deg: 66.65
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/3.823,
with a half field of 66.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10.463 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3375 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.9695 | 1.883 / 40.76 | element 1, stop |
| 3 | -1.4018 | 0.0773 | air |  |
| 4 | 2.2698 | 0.4934 | 1.883 / 40.76 | element 2 |
| 5 | infinity | 0.8438 | 1.494 / 75 |  |
| 6 | infinity | 0.3385 | 1.52287 / 59.89 |  |
| 7 | infinity | -2.45201e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 66.65 deg | 0.957 | mm | 0.0191 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
