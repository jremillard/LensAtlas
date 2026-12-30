# Lens of a disposable camera, 2 plastic elements, 29.4 mm, f/9.7

- lens: US5631777A/example-2
- source: US5631777A
- example: Example 2
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.4
- f_number: 9.7
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: AI

## Description

Two plastic lenses of positive power for a camera that is sold with the film inside. The stop is
behind them. From the patent "Photographing lens for lens-fitted film unit or fixed focus lens
camera".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.66 | 1.25 | 1.492 / 57 | element 1, plastic, asphere |
| 2 | 5.52 | 0.8 | air |  |
| 3 | -47.71 | 1.89 | 1.583 / 30 | element 2, plastic |
| 4 | -24.784 | 0.1 | air | asphere |
| 5 | infinity | 25.636 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.39662 | 1.5614E-04 | 9.2268E-05 | -1.0085E-05 | 4.4547E-07 |
| 4 | 5.1122e-05 | 4.2223E-05 | 4.2695E-05 | 5.6878E-06 | -7.7589E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.4 | mm | 0.118 | printed | head of Example 2 |
| f_1 | focal length of element 1 |  | 41.41 | mm | 0.34 | printed | text after Table 2, f/f1 = 0.71 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
