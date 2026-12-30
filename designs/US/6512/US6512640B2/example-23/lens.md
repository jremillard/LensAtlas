# Coupling lens and objective for optical discs, NA 0.85, 405 nm

- lens: US6512640B2/example-23
- source: US6512640B2
- example: Example 23 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 75.0249
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

The optics of an optical disc player by Konica: a coupling lens (two cemented lenses, the last face
aspheric) and an objective with a very large aperture for a cover layer of 0.1 mm. The coupling lens
corrects the color error of the objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.342 from surface 1.
- Stop: surface 4, diameter 3.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.926 | 1.6 | 1.91409 / 23.8 | coupling lens |
| 2 | 2.024 | 2.2 | 1.71548 / 53.2 | coupling lens |
| 3 | -3.518 | 5 | air | asphere |
| 4 | 1.175 | 2.602 | 1.5253 / 59.5 | objective, asphere |
| 5 | -1.042 | 0.357 | air | asphere |
| 6 | infinity | 0.1 | 1.6195 / 30 | cover layer of the disc |
| 7 | infinity | -0.0006892 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.270078 | 4.25585E-04 | -9.68014E-04 | 3.15494E-04 | -9.70417E-05 | 0 | 0 | 0 |
| 4 | -0.682004 | 1.80213E-02 | 3.68416E-03 | 1.40365E-03 | 3.42876E-04 | -3.11534E-05 | 1.03341E-04 | 1.41728E-05 |
| 5 | -29.37378 | 2.97543E-01 | -4.23018E-01 | 2.95535E-01 | -8.2929E-02 | -2.52257E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.33 | 1 | 0.006 | printed | row 0.1 to 0.5 of the table of examples, two digits |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the size of the diaphragm is 2 x focal length x numerical aperture of the objective (2 x
  1.765 mm x 0.85 = 3 mm).
- Check: the wave error on the axis is 0.007 waves (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
