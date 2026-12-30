# Lens of a disposable camera, 2 plastic elements, 29.28 mm, f/9.7

- lens: US5631777A/example-1
- source: US5631777A
- example: Example 1
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.28
- f_number: 9.7
- half_field_deg: 37.3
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
- Half field: 37.3 degrees.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.195 | 1.5 | 1.492 / 57 | element 1, plastic, asphere |
| 2 | 6.756 | 1.2 | air |  |
| 3 | -63.412 | 1.7 | 1.492 / 57 | element 2, plastic |
| 4 | -34.397 | 0.1 | air |  |
| 5 | infinity | 24.644 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.07133 | -8.8187E-05 | 3.0656E-05 | -2.4086E-06 | 5.7619E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.28 | mm | 0.117 | printed | head of Example 1 |
| f_1 | focal length of element 1 |  | 34.69 | mm | 0.26 | printed | text after Table 1, f/f1 = 0.844 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
