# Endoscope objective, 3 elements, 1 mm, f/3.896

- lens: US6134056A/embodiment-21
- source: US6134056A
- example: Embodiment 21 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.896
- half_field_deg: 56.4
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/3.896,
with a half field of 56.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 14.387 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3996 | 1.883 / 40.78 | element 1 |
| 2 | 1.1168 | 0.0959 | air |  |
| 3 | infinity | 0.7541 | 1.883 / 40.78 | element 2, stop |
| 4 | -0.8091 | 0.0799 | air |  |
| 5 | infinity | 0.9037 | 1.514 / 75 | element 3 |
| 6 | -1.705 | 0.1987 | air |  |
| 7 | infinity | 1.1675 | 1.51633 / 64.15 |  |
| 8 | infinity | -8.34485e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 21 in text.md |
| ih | image height of the chief ray, magnitude | 56.4 deg | 0.847 | mm | 0.0169 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
