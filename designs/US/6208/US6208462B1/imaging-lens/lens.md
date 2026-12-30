# Tube lens of a microscope, 188 mm

- lens: US6208462B1/imaging-lens
- source: US6208462B1
- example: Embodiment, lens 10b of FIG. 3, in text.md
- type: microscope tube lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A cemented lens of two elements by Olympus that forms the final image from parallel light in the
observation tube of a microscope.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.2865 | 3.6215 | 1.48749/70.21 |  |
| 2 | -62.7782 | 4.5828 | 1.7495/35.27 |  |
| 3 | -123.3704 | 186.6402 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | size of the image with the conversion lens over that without it | both groups of this patent together | 1 |  | 0.03 | printed | text.md: such a combined optical system has a magnification of 1x |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated focal length: 187.86 mm. With the conversion lens of this patent (-192.16 mm) the total
  magnification is 0.978, "about 1" as the text says.
- The table was read by an AI from the text of the patent and traced before it was taken.
