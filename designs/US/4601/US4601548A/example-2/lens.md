# Microlens for endoscopes in water, 0.37 mm

- lens: US4601548A/example-2
- source: US4601548A
- example: Example 2, in text.md
- type: endoscope objective
- elements: 1
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A single tiny lens of 0.5 mm diameter that forms the image of something in water on the end of a
bundle of glass fibers. It is made for thin endoscopes for blood vessels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1, in a medium 1.333.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: 0.5 mm diameter at the stop.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3 | 0.52 | 1.8 |  |
| 2 | -0.38 | 0.2211096 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | on the side of the image | 0.367 | mm | 0.00147 | printed | Example 2, in text.md: f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 10 mm is used here. The focal length does not depend on it.
- Example 1 of the patent is left out: r1 0.59, r2 0.42 and l 0.45 mm give a focal length of 0.382
  mm, not the printed 0.387. With l between 0.50 and 0.55 it would fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
