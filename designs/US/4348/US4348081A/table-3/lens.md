# Projection lens for a television tube, 86.16 mm, F/0.85

- lens: US4348081A/table-3
- source: US4348081A
- example: Table III, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.16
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

- Object at a distance of 2908.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.86 | 12.84 | 1.492 / 57.1 | asphere |
| 2 | 21986.96 | 43.32 | air |  |
| 3 | 125.08 | 26.3 | 1.492 / 57.1 |  |
| 4 | -102.57 | 0.33 | air | asphere |
| 5 | 186.4 | 9.24 | 1.492 / 57.1 |  |
| 6 | 1566.49 | 36.72 | air | asphere |
| 7 | -38.11 | 2 | 1.492 / 57.1 | field lens, asphere |
| 8 | infinity | 0.07 | air |  |
| 9 | infinity | 9 | 1.501 / 56.3 | window of the picture tube |
| 10 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.326 | -7.128E-07 | -1.678E-11 | -4.786E-14 | -1.534E-18 |
| 4 | -5.183 | -1.335E-07 | -6.192E-12 | 4.477E-15 | 1.575E-18 |
| 6 | 0.01 | -5.7E-07 | -1.348E-10 | 1.831E-14 | 1.097E-17 |
| 7 | -5.599 | -1.224E-05 | 9.949E-09 | -5.961E-12 | 1.8E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.16 | mm | 0.86 | printed | head of Table III |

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
