# Date printing lens of a camera, 2 elements, 0.6x

- lens: US5721994A/embodiment-1-second-mode
- source: US5721994A
- example: Embodiment 1, second mode in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.676
- magnification: 0.6
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens by Olympus that copies the date from a display on the film, 0.6 times its size. It is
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

- Object at a distance of 10.358 from surface 1.
- Stop: surface 1.
- F-number 4.8 (effective, on the side of the film).
- Field: not given in the text.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 4.782 | 9.4 | 1.48993 / 57.66 | element 1 |
| 3 | -5.358 | 2.3 | air | asphere |
| 4 | -5.808 | 3.6 | 1.48993 / 57.66 | element 2, asphere |
| 5 | -2.563 | 4.142655 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 2.4044E-03 | -1.9065E-03 | 8.1215E-04 |
| 4 | 2 | -1.2105E-02 | -4.2911E-03 | 8.5125E-04 |
| 5 | 0 | 2.881E-03 | -3.4962E-04 | 2.5709E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.6 |  | 0.0072 | printed | Embodiment 1, second mode in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance was calculated from the printed magnification. The distance from object to
  film is then the printed one.
- Distance from object to film: 30 mm, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
