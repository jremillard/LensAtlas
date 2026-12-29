# Projection lens for a television tube, 161.5 mm, F/1.36

- lens: US4348081A/table-9
- source: US4348081A
- example: Table IX, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 161.5
- f_number: 1.36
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

- Object at a distance of 1892.8 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 295.91 | 12.4 | 1.492 / 57.1 | asphere |
| 2 | infinity | 157.8 | air |  |
| 3 | 124.43 | 26.77 | 1.492 / 57.1 |  |
| 4 | -247.76 | 119 | air | asphere |
| 5 | -65.61 | 2 | 1.492 / 57.1 | field lens, asphere |
| 6 | infinity | 0.02 | air |  |
| 7 | infinity | 10 | 1.522 / 59.2 | window of the picture tube |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.326 | -4.807E-08 | 1.293E-12 | -4.013E-16 | 2.201E-20 |
| 4 | -5.183 | 4.615E-08 | 8.841E-13 | -5.635E-16 | 4.264E-20 |
| 5 | -5.599 | -1.975E-06 | 5.394E-10 | -1.015E-13 | 6.804E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 161.5 | mm | 1.61 | printed | head of Table IX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheres are the usual ones of this maker: K is a conic constant, D, E, F and G belong to r to
  the power 4, 6, 8 and 10. The equation itself is a picture in the patent.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the back of the window, where the phosphor is.
- The focal length comes out 0.2 to 1 % longer than printed. The indices are for the d line, but the
  tube is green, where they are a little higher.
- The patent leaves the radii of surfaces 2, 6, 7 and 8 empty in this table. They are flat, as in
  the other tables of the same kind.
- The table was read by an AI from the text of the patent and traced before it was taken.
