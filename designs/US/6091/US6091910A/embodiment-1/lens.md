# Finder eyepiece with pentaprism, first embodiment, 22 mm

- lens: US6091910A/embodiment-1
- source: US6091910A
- example: First Embodiment in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22
- half_field_deg: 12.8
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of the finder of a single-lens reflex digital camera by Olympus, with the pentaprism
that turns the picture upright. The last face of the prism is curved. The prism is listed unfolded.
The image is the picture on the small finder screen, 10 mm across.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The eyepiece is traced from the eye to the picture that it shows, against the light of the real
  camera. The patent lists the surfaces from the picture, so the order is turned round and the radii
  have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Half field: 12.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.4907 | air | stop |
| 2 | -8.4362 | 1.2 | 1.80518 / 25.43 | element 1 |
| 3 | -10.5578 | 1.8283 | air | asphere |
| 4 | -16.548 | 4 | 1.60311 / 60.68 | element 2, asphere |
| 5 | -7.6141 | 0.5 | air |  |
| 6 | 288.0113 | 39.57 | 1.60311 / 60.68 | element 3 |
| 7 | infinity | 1.781185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.2789E-04 | 5.8462E-06 | 0 |
| 4 | 0 | -2.4415E-05 | -1.5628E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22 | mm | 0.088 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image is the picture on the finder screen. For an eye at rest it would lie 0.48 mm beyond the
  screen of the patent; the screen itself is seen with -1.0 dioptre.
- The focal length is not printed itself. It follows from the printed ratio L/(np fE) = 1.122 with
  the way L through the prism.
- The half field is calculated from the printed height of the picture, 5 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
