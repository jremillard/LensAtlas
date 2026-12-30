# Date printing lens of a camera, 2 elements, 0.7x

- lens: US5721994A/embodiment-8-second-mode
- source: US5721994A
- example: Embodiment 8, second mode in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.9493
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

- Object at a distance of 11.32 from surface 1.
- Stop: surface 1.
- F-number 8 (effective, on the side of the film).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 6.05 | 6.66 | 1.48993 / 57.66 | element 1 |
| 3 | -5.427 | 2.31 | air | asphere |
| 4 | 86.785 | 5.65 | 1.48993 / 57.66 | element 2 |
| 5 | -7.207 | 3.86 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.4488 | 1.7587E-03 | -2.1356E-04 | 4.5908E-05 |
| 5 | -0.0441 | 8.8525E-04 | -3.492E-04 | 5.7362E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface |  | 3.86 | mm | 0.08 | printed | Embodiment 8, second mode in text.md |
| m | magnification |  | -0.7 |  | 0.0084 | printed | Embodiment 8, second mode in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Distance from object to film: 30 mm, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
