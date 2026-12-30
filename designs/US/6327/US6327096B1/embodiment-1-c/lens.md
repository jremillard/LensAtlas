# Endoscope relay lens with a gradient rod, 1 times, NA 0.085, embodiment 1-C

- lens: US6327096B1/embodiment-1-c
- source: US6327096B1
- example: Embodiment 1-C in text.md
- type: endoscope relay
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- magnification: 1
- numerical_aperture: 0.085
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a rigid endoscope by Olympus: it hands the picture on inside the tube in its own
size. Two long glass rods stand around a short gradient rod whose refractive index falls from the
axis to the rim.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 5 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Numerical aperture at the object 0.085.
- Field: image heights up to 0.98.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 21 | 1.62004 / 36.3 |  |
| 2 | infinity | 2.4092 | air |  |
| 3 | infinity | 4.1816 | gradient 1 |  |
| 4 | infinity | 2.4092 | air |  |
| 5 | infinity | 21 | 1.62004 / 36.3 |  |
| 6 | -10 | 5 | air | to the image |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.664 | -1.038E-02 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | Embodiment 1-C |
| image | paraxial image distance |  | 5 | mm | 0.02 | printed | Embodiment 1-C, f_B |
| length | distance from the object to the image, IO |  | 60.5 | mm | 0.6 | printed | Embodiment 1-C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The gradient rod is a piece of a rod that the patent uses in several lenses at once; only its
  length is different.
- The dispersion of the gradient is given in the patent by the constants V_0 = 38.2 (Abbe number on
  the axis) and V_1 = V_2 = 300. The table here has the d line only.
- The printed distances add up to 61.0000 mm from the object to the image (printed 60.5 mm). The
  image distance and the magnification follow from the table.
- Radius 1 is printed "10,000" with a comma; it is 10.000, as the lens is symmetrical.
- The table was read by an AI from the text of the patent and traced before it was taken.
