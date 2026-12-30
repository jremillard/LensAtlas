# Eyepiece, 2 elements, 20 mm

- lens: US6249388B1/embodiment-2
- source: US6249388B1
- example: Embodiment 2 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Asahi (Pentax) from the patent "Eyepiece lens system", for the picture of an
objective, as in a camera with a real finder picture. Two lenses stand far apart, one of them with
an aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 9 in front of surface 1, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 6.62 | 1.58547 / 29.9 | element 1 |
| 2 | 8.359 | 18.54 | air |  |
| 3 | 15.79 | 3 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -12.22 | 11.97756 | air | to the picture of the objective |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | -2.135E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the objective to the eye. Here the order is turned around: the
  light comes from the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
