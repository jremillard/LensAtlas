# Endoscope objective, 2 elements, 1 mm, f/4.622

- lens: US6134056A/embodiment-7
- source: US6134056A
- example: Embodiment 7 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.622
- half_field_deg: 66.45
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/4.622,
with a half field of 66.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.542 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3417 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.0146 | 1.72916 / 54.68 | element 1, stop |
| 3 | -1.273 | 0.0285 | air |  |
| 4 | 2.0331 | 0.4481 | 1.883 / 40.76 | element 2 |
| 5 | infinity | 0.1139 | air |  |
| 6 | infinity | 0.9111 | 1.514 / 75 |  |
| 7 | infinity | 0.2278 | 1.52287 / 59.89 |  |
| 8 | infinity | -5.40913e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 66.45 deg | 0.936 | mm | 0.0187 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
