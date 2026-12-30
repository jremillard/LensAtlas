# Eyepiece of one gradient-index lens, 10 times

- lens: US5986817A/example-3
- source: US5986817A
- example: Example 3, in text.md
- type: eyepiece
- elements: 1
- surfaces: sphere, gradient index
- materials: gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 25.0
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a microscope, telescope or viewfinder, by Olympus. The index of the lens falls from
the middle to the edge, so a single lens does what usually takes several. The table runs from the
eye to the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis.

## System

- Object at infinity.
- Stop: 24 in front of surface 1.
- Entrance pupil diameter 12.
- Field: image heights up to 6.
- Image plane: the paraxial focus, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7753 | 24.33 | gradient 1 |  |
| 2 | 29.2868 | 13.464 | air |  |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.7 | -1.13590e-03 | 1.72210e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | 250 mm divided by the printed magnification of 10, Example 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Color: the patent gives V0 = 50 and V1 = V2 = 295.2. V0 = (N0-1)/(N0F - N0C), V1 = N1/(N1F - N1C)
  and so on.
- Ray trace through the gradient: focal length 25.00 mm, paraxial focus 13.46 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
