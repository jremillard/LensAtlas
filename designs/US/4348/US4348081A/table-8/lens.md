# Projection lens for a television tube, 86.06 mm, F/1.63

- lens: US4348081A/table-8
- source: US4348081A
- example: Table VIII, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.06
- f_number: 1.63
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

- Object at a distance of 808.49 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.41 | 7.32 | 1.492 / 57.1 | asphere |
| 2 | infinity | 72.25 | air |  |
| 3 | 80.59 | 12.63 | 1.492 / 57.1 |  |
| 4 | -120.47 | 66.57 | air | asphere |
| 5 | -33.11 | 4 | 1.492 / 57.1 | field lens, asphere |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 5 | 1.522 / 59.2 | window of the picture tube |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.326 | -3.59E-07 | -4.365E-11 | 2.916E-15 | -3.065E-18 |
| 4 | -5.183 | 1.889E-08 | -1.168E-12 | 3.344E-14 | -2.635E-17 |
| 5 | -5.6 | -9.383E-06 | 5.695E-09 | -2.003E-12 | 1.016E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.06 | mm | 0.86 | printed | head of Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheres are the usual ones of this maker: K is a conic constant, D, E, F and G belong to r to
  the power 4, 6, 8 and 10. The equation itself is a picture in the patent.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the back of the window, where the phosphor is.
- The focal length comes out 0.2 to 1 % longer than printed. The indices are for the d line, but the
  tube is green, where they are a little higher.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.6 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
