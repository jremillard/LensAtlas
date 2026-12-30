# Camera finder with relay lenses and prisms, 58.6 mm

- lens: US6137963A/table-1
- source: US6137963A
- example: The table of the finder in text.md
- type: eyepiece
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -58.581
- wavelength_um: 0.5876
- reading: AI

## Description

The finder of a single-lens reflex camera by Asahi Kogaku that records on a developing film. The
picture on the focusing screen is seen through a long row of prisms and lenses: a condenser lens, a
Porro prism, a first lens group, a relay lens that makes a second picture, an erecting prism and the
eyepiece. The prisms are listed unfolded. The image is the picture on the focusing screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The eyepiece is traced from the eye to the picture that it shows, against the light of the real
  camera. The patent lists the surfaces from the picture, so the order is turned round and the radii
  have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3 mm
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | stop |
| 2 | -20.14 | 1.2 | 1.80518 / 25.4 | element 1 |
| 3 | -54.4 | 3.89 | 1.6228 / 57 | element 2 |
| 4 | -21.95 | 0.24 | air |  |
| 5 | -1430.84 | 3.65 | 1.744 / 44.8 | element 3 |
| 6 | -27 | 0.24 | air |  |
| 7 | 52.2 | 3.2 | 1.8061 / 40.9 | element 4 |
| 8 | -94.43 | 1.02 | air |  |
| 9 | infinity | 29.72 | 1.56883 / 56.3 | prism, unfolded |
| 10 | infinity | 0.9 | air |  |
| 11 | infinity | 49.71 | 1.51633 / 64.1 | prism, unfolded |
| 12 | infinity | 1 | air |  |
| 13 | 30.39 | 2.8 | 1.717 / 47.9 | element 5 |
| 14 | -59.2 | 0.24 | air |  |
| 15 | 18 | 3.02 | 1.7859 / 44.2 | element 6 |
| 16 | 39.01 | 0.58 | air |  |
| 17 | 14.79 | 7.1 | 1.55963 / 61.2 | element 7 |
| 18 | -21.27 | 1.2 | 1.80518 / 24.5 | element 8 |
| 19 | 7.6 | 21.91 | air |  |
| 20 | -320 | 0.8 | 1.80518 / 25.4 | element 9 |
| 21 | 43 | 5.7 | 1.744 / 44.8 | element 10 |
| 22 | -38.13 | 0.1 | air |  |
| 23 | infinity | 100 | 1.7725 / 49.6 | prism, unfolded |
| 24 | infinity | 0.1 | air |  |
| 25 | 78 | 3.5 | 1.80518 / 24.5 | element 11 |
| 26 | infinity | 4.934143 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen | distance of the focusing screen from the last surface | light that converges to a point 1 m in front of the eye (-1 dioptre) | 1.6 | mm | 0.15 | printed | d of surface 1 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length. The table gives -58.6 mm; the minus sign comes from
  the second picture inside. The focusing screen, which the patent puts 1.60 mm before the condenser
  lens, is seen with -0.97 dioptre, as usual for finders. That proves the table.
- The space between surfaces 5 and 6 is empty in the table of this patent. The sister patent
  US6314247B1 prints 0.10.
- The distance of the eye from the last lens is not printed; 20 mm is assumed here. No other value
  depends on it.
- US6314247B1 has the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.
