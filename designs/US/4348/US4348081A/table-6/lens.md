# Projection lens for a television tube, 85.69 mm, F/0.85

- lens: US4348081A/table-6
- source: US4348081A
- example: Table VI, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 85.69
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

- Object at a distance of 2941.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.53 | 13.13 | 1.492 / 57.1 | asphere |
| 2 | infinity | 41.46 | air |  |
| 3 | 125.97 | 26.84 | 1.492 / 57.1 |  |
| 4 | -100.19 | 0.1 | air | asphere |
| 5 | 202.04 | 11.21 | 1.492 / 57.1 |  |
| 6 | 4197.97 | 35.41 | air | asphere |
| 7 | -34.63 | 2 | 1.492 / 57.1 | field lens, asphere |
| 8 | infinity | 0.07 | air |  |
| 9 | infinity | 9 | 1.501 / 56.3 | window of the picture tube |
| 10 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.326 | -7.347E-07 | -2.408E-11 | -4.894E-14 | -1.35E-18 |
| 4 | -5.183 | -1.49E-07 | -1.751E-11 | 1.181E-14 | 2.882E-18 |
| 6 | 0.01 | -6.043E-07 | -1.634E-10 | -8.278E-15 | 1.713E-17 |
| 7 | -5.599 | -1.266E-05 | 1.026E-08 | -6.781E-12 | 2.26E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.69 | mm | 0.86 | printed | head of Table VI |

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
