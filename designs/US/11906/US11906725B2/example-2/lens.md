# Illumination lens of an endoscope, two elements, example 2

- lens: US11906725B2/example-2
- source: US11906725B2
- example: Example 2, tables 3 and 4 in text.md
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

- Object at a distance of 0.7602 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. The light comes from every point of the fiber bundle in a wide
  cone. Use a numerical aperture of 0.3 at the object for drawings.
- Field: object heights up to 0.95.
- Image: not a sharp one is wanted. The last thickness is the paraxial image of the end of the fiber
  bundle.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4059 | 1.0558 | 2.05090 / 26.94 |  |
| 2 | -14.0864 | 0.0985 | air |  |
| 3 | 1.4388 | 2.1821 | 2.00100 / 29.13 |  |
| 4 | infinity | 4.126926 | air | front face, towards the tissue |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed condition values 1.18, 3.24 and 0.92 of the expressions (1), (2) and (3) follow from
  the table: 1.18, 3.24 and 0.92.
- The fiber bundle has the diameter 1.9 and ends 0.7602 in front of surface 1. The light leaves
  through the plane front face.
- The table was read by an AI from the text of the patent and traced before it was taken.
