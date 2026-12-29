# Projection lens for a television tube, 86.04 mm, F/0.85

- lens: US4348081A/table-4
- source: US4348081A
- example: Table IV, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.04
- f_number: 0.85
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens. It throws the picture of a bright
one-color tube on a screen. It has a weak front lens, one or two strong lenses, and a negative field
lens close to the tube, mostly of acrylic with aspheres. Light goes from the screen to the tube in
the table. The last element is the window of the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2732.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.35 | 11.52 | 1.492 / 57.1 | asphere |
| 2 | 1924.8 | 42.33 | air |  |
| 3 | 129.91 | 27.8 | 1.492 / 57.1 | asphere |
| 4 | -118.98 | 0 | air |  |
| 5 | 148.38 | 10.97 | 1.492 / 57.1 | asphere |
| 6 | 13409.13 | 37.84 | air |  |
| 7 | -38.03 | 2 | 1.492 / 57.1 | field lens, asphere |
| 8 | infinity | 0.07 | air |  |
| 9 | infinity | 9 | 1.501 / 56.3 | window of the picture tube |
| 10 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.326 | -7.191E-07 | -9.177E-12 | -4.67E-14 | -1.791E-18 |
| 3 | -1 | -1.232E-08 | -6.531E-12 | -2.263E-15 | -8.525E-19 |
| 5 | -1 | 2.028E-07 | 1.26E-10 | 2.751E-14 | 2.374E-18 |
| 7 | -5.599 | -1.143E-05 | 9.417E-09 | -6.63E-12 | 2.404E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.04 | mm | 0.86 | printed | head of Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheres are the usual ones of this maker: K is a conic constant, D, E, F and G belong to r to
  the power 4, 6, 8 and 10. The equation itself is a picture in the patent.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the back of the window, where the phosphor is.
- The focal length comes out 0.2 to 1 % longer than printed. The indices are for the d line, but the
  tube is green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
