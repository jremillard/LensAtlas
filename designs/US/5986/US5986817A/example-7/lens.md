# Eyepiece of one gradient-index lens and a field lens, 9.2 times

- lens: US5986817A/example-7
- source: US5986817A
- example: Example 7, in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, gradient index
- materials: gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 27.17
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
- Image plane: the paraxial focus, calculated. It lies in front of the last surface, inside the
  eyepiece.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 17.74 | gradient 1 |  |
| 2 | 60.5658 | 23 | air |  |
| 3 | -37.6292 | 3 | 1.51633/64.15 |  |
| 4 | -23.8682 | -7.48 | air |  |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.65 | -1.48440e-03 | 3.88140e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.174 | mm | 0.109 | printed | 250 mm divided by the printed magnification of 9.2, Example 7, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Color: the patent gives V0 = 50 and V1 = V2 = 240.4. V0 = (N0-1)/(N0F - N0C), V1 = N1/(N1F - N1C)
  and so on.
- Ray trace through the gradient: focal length 27.27 mm, paraxial focus -7.48 mm behind the last
  surface.
- The gradient lens is that of example 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
