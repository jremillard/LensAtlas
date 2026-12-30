# Date printing lens of a camera, 2 elements, 0.7x

- lens: US5721994A/embodiment-4-second-mode
- source: US5721994A
- example: Embodiment 4, second mode in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.2162
- magnification: 0.7
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens by Olympus that copies the date from a display on the film, 0.7 times its size. It is
made of plastic. A mirror face inside the long lens turns the light; it is drawn straight here. In
the second mode the lens works for the other picture size of the camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant P as 1 for a sphere. K here is P - 1.

## System

- Object at a distance of 14.026 from surface 1.
- Stop: surface 1.
- F-number 8.7 (effective, on the side of the film).
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 6.28 | 9.7 | 1.48993 / 57.66 | element 1 |
| 3 | -4.236 | 2.8 | air | asphere |
| 4 | -4.615 | 3.2 | 1.48993 / 57.66 | element 2 |
| 5 | -5.123 | 5.074255 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1.5 | -4.955E-04 | -1.6538E-04 | 1.0243E-04 |
| 5 | -1.5 | 3.5973E-04 | 6.78E-04 | -4.6321E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.7 |  | 0.0084 | printed | Embodiment 4, second mode in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance was calculated from the printed magnification. The distance from object to
  film is then the printed one.
- Distance from object to film: 35 mm, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
