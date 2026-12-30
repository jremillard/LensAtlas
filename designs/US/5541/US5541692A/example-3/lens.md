# Triplet with rear diaphragm for a camera with a bent film, f = 27.5 mm, F/5.7

- lens: US5541692A/example-3
- source: US5541692A
- example: Example 3
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 5.7
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: AI

## Description

A simple three-lens objective by Konica for a very small camera for roll film. The diaphragm stands
behind the lens. The film is bent lengthwise like a part of a cylinder, because the sharp picture of
so simple a lens is bent too. The first and second lens are of plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 17.25.
- Image plane: a film bent along its length with the radius -100. The patent does not print its
  distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.978 | 2.4 | 1.49200 / 57.0 |  |
| 2 | 21.421 | 0.55 | air |  |
| 3 | -38.31 | 0.9 | 1.58300 / 30.0 | asphere |
| 4 | 9.842 | 0.72 | air |  |
| 5 | 30.541 | 1.2 | 1.74320 / 49.3 |  |
| 6 | -22.091 | 0.1 | air |  |
| 7 | infinity | 23.04479 | air | diaphragm, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 72.568 | 9.756E-05 | 1.3464E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.5 | mm | 0.11 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: half the printed diagonal of the picture, 34.5 mm.
- The film is a part of a cylinder; its ends are nearer to the lens. In the short direction it is
  straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
