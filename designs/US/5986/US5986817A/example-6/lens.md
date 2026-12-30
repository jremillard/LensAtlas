# Eyepiece of one gradient-index lens and a field lens, 10.4 times

- lens: US5986817A/example-6
- source: US5986817A
- example: Example 6, in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, gradient index
- materials: gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 24.04
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a microscope, telescope or viewfinder, by Olympus. The index of the lens falls from
the middle to the edge, so a single lens does what usually takes several. A field lens on the side
of the picture moves the pupil. The table runs from the eye to the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis.

## System

- Object at infinity.
- Stop: 15 in front of surface 1.
- Entrance pupil diameter 10.
- Field: image heights up to 6.
- Image plane: the paraxial focus, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -225.7576 | 16.9 | gradient 1 |  |
| 2 | 81.1557 | 15 | air |  |
| 3 | 63.0816 | 3 | 1.51633/64.15 |  |
| 4 | -423.5582 | 2.2 | air |  |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.7 | -1.58630e-03 | 5.68780e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.038 | mm | 0.0962 | printed | 250 mm divided by the printed magnification of 10.4, Example 6, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Color: the patent gives V0 = 45 and V1 = V2 = 327.6. V0 = (N0-1)/(N0F - N0C), V1 = N1/(N1F - N1C)
  and so on.
- Ray trace through the gradient: focal length 24.08 mm, paraxial focus 2.20 mm behind the last
  surface.
- The first radius is printed -227.7576 in example 4 and -225.7576 in example 6, which is the same
  lens with a field lens behind it. The focal length is 25.001 mm with -225.7576, as exact as in the
  other examples, and 24.987 mm with -227.7576. So -225.7576 is taken in both.
- The table was read by an AI from the text of the patent and traced before it was taken.
