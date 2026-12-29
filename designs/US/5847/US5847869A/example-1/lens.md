# Microscope relay lens, 6 elements, 90.5 mm

- lens: US5847869A/example-1
- source: US5847869A
- example: Example 1
- type: microscope relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.5
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Nikon Corporation from the patent "Microscope photography lens system".
It has 6 elements with spherical surfaces only. The focal length is 90.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.434 | 5 | 1.804109 / 46.55 | element 1 |
| 2 | infinity | 7 | 1.625882 / 35.7 | element 2 |
| 3 | 52.116 | 29.9 | air |  |
| 4 | -8.994 | 1 | 1.748099 / 52.3 | element 3 |
| 5 | infinity | 4.5 | 1.69895 / 30.04 | element 4 |
| 6 | -13.623 | 12.7 | air |  |
| 7 | 51.413 | 1 | 1.784702 / 26.05 | element 5 |
| 8 | 15.953 | 5 | 1.620409 / 60.14 | element 6 |
| 9 | -25.211 | -18.22882 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.5 | mm | 0.362 | printed | table or the text next to it |

## Printed but not compared

- Magnification 2: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- The patent uses this lens with an object 15 in front of the first surface, at a magnification of
  -2, with a numerical aperture of 0.04.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to a height of 21.6 on the film, for an
  intermediate image as the object.
- Aperture: the plots of the patent are labelled with a numerical aperture of 0.04, for an
  intermediate image as the object.
