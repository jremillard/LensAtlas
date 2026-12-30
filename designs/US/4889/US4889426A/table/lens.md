# Tube lens of a microscope photometer

- lens: US4889426A/table
- source: US4889426A
- example: Table at the end of the description, FIG. 6, in text.md
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A tube lens for microscopes by Carl Zeiss. It makes the intermediate picture that the eyepiece
shows. Its last surface is left uncoated and has a radius equal to the focal length, so that it
mirrors the lit measuring aperture of the photometer sharply into the same picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.09 | 3.5 | 1.50137 / 56.41 |  |
| 2 | -29 | 2.5 | 1.62588 / 35.70 |  |
| 3 | -66.355 | 1.3 | air |  |
| 4 | infinity | 2.5 | 1.52249 / 59.48 |  |
| 5 | 160.79 | 160.6391 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface, light from infinity |  | 160.79 | mm | 0.65 | printed | text: the last surface, radius 160.79, mirrors the aperture into the focus |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 166.6 mm. The tube lens of the example before (FIG. 4)
  has 160 mm.
- The printed condition is that the light mirrored at the last surface comes back to the focus. So
  the focus lies one radius, 160.79 mm, behind this surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
