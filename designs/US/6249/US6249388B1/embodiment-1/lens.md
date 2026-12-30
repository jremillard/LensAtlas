# Eyepiece, 2 elements, 20 mm

- lens: US6249388B1/embodiment-1
- source: US6249388B1
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Asahi (Pentax) from the patent "Eyepiece lens system", for the picture of an
objective, as in a camera with a real finder picture. Two lenses stand far apart.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 8.2 in front of surface 1, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.883 | 2.79 | 1.84666 / 23.8 | element 1 |
| 2 | 17.612 | 22.54 | air |  |
| 3 | 13.88 | 2 | 1.6968 / 55.5 | element 2 |
| 4 | -48.392 | 9.31812 | air | to the picture of the objective |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the objective to the eye. Here the order is turned around: the
  light comes from the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
