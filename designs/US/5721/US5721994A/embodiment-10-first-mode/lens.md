# Date printing lens of a camera, 1 element, 1x

- lens: US5721994A/embodiment-10-first-mode
- source: US5721994A
- example: Embodiment 10, first mode in text.md
- type: relay lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.333
- magnification: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens by Olympus that copies the date from a display on the film, 1 times its size. It is
made of plastic. A mirror face inside the long lens turns the light; it is drawn straight here. In
the first mode the lens works for the normal picture size of the camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant P as 1 for a sphere. K here is P - 1.

## System

- Object at a distance of 13.69 from surface 1.
- Stop: surface 3.
- F-number 8 (effective, on the side of the film).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.51 | 2.6 | 1.48993 / 57.66 | element 1, asphere |
| 2 | -6.964 | 0.2 | air | asphere |
| 3 | infinity | 13.51 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.0525 | -3.9126E-04 | 0 | 0 |
| 2 | 5.0086 | 1.0003E-02 | -1.9925E-02 | 1.4302E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface |  | 13.51 | mm | 0.08 | printed | Embodiment 10, first mode in text.md |
| m | magnification |  | -1 |  | 0.012 | printed | Embodiment 10, first mode in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image calculated from the table lies 0.05 to 0.07 mm behind the printed film, a small rounding
  fault of the patent.
- Distance from object to film: 30 mm, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
