# Finder eyepiece with Porro prism, second embodiment, 22.6 mm

- lens: US6091910A/embodiment-2
- source: US6091910A
- example: Second Embodiment in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.6
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of the finder of a single-lens reflex digital camera by Olympus, with the Porro prism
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
- Half field: 12.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.5 | air | stop |
| 2 | -23.754 | 1.3 | 1.58423 / 30.49 | element 1 |
| 3 | 48.009 | 2.3 | air | asphere |
| 4 | 27.438 | 6.1165 | 1.49241 / 57.66 | element 2, asphere |
| 5 | -14.907 | 0.3 | air |  |
| 6 | 27.198 | 38 | 1.5254 / 56.25 | element 3 |
| 7 | infinity | 1.512205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -5.1686E-05 | 7.8733E-07 | -4.1723E-09 |
| 4 | 0 | -1.0531E-04 | 7.7711E-07 | -4.5344E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.6 | mm | 0.0904 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the thickness d7 is printed as 1.8283, the number of d7 in the first
  embodiment, and taken as 6.1165. This value gives the focal length of 22.6 mm that follows from
  three printed ratios (with 1.8283 it is 24.0), leaves the screen at exactly -1.0 dioptre, and
  brings the light together within 0.013 mm at the edge of the picture instead of 0.6 mm.
- The image is the picture on the finder screen. For an eye at rest it would lie 0.51 mm beyond the
  screen of the patent; the screen itself is seen with -1.0 dioptre.
- The focal length is not printed itself. It follows from the printed ratio L/(np fE) = 1.102 with
  the way L through the prism.
- The half field is calculated from the printed height of the picture, 5 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
