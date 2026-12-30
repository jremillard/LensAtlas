# Illumination lens of an endoscope, two elements, example 3

- lens: US11906725B2/example-3
- source: US11906725B2
- example: Example 3, tables 5 and 6 in text.md
- type: illumination
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

The small lens in the tip of an endoscope that spreads the light of a glass fiber bundle over the
tissue, by Fujifilm, from the patent "Illumination lens, illumination optical system, and
endoscope". The patent scales it to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.7112 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. The light comes from every point of the fiber bundle in a wide
  cone. Use a numerical aperture of 0.3 at the object for drawings.
- Field: object heights up to 0.925.
- Image: not a sharp one is wanted. The last thickness is the paraxial image of the end of the fiber
  bundle.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4776 | 1.2374 | 2.00100 / 29.13 |  |
| 2 | -5.2597 | 0.0996 | air |  |
| 3 | 1.3555 | 1.849 | 1.88299 / 40.78 |  |
| 4 | infinity | 3.174761 | air | front face, towards the tissue |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed condition values 0.66, 2.02 and 0.69 of the expressions (1), (2) and (3) follow from
  the table: 0.66, 2.02 and 0.69.
- The fiber bundle has the diameter 1.85 and ends 0.7112 in front of surface 1. The light leaves
  through the plane front face.
- The table was read by an AI from the text of the patent and traced before it was taken.
