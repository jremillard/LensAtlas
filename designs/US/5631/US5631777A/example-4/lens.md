# Lens of a disposable camera, 2 plastic elements, 29.48 mm, f/9.7

- lens: US5631777A/example-4
- source: US5631777A
- example: Example 4
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.48
- f_number: 9.7
- half_field_deg: 38.0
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
- Half field: 38.0 degrees.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.045 | 1.76 | 1.492 / 57 | element 1, plastic, asphere |
| 2 | 4.886 | 0.8 | air |  |
| 3 | -42.743 | 1.08 | 1.492 / 57 | element 2, plastic |
| 4 | -12.139 | 0.1 | air | asphere |
| 5 | infinity | 25.807 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4858 | -2.2692E-04 | 5.8355E-05 | -9.8693E-06 | 2.2458E-07 |
| 4 | -0.0005308 | -1.0686E-03 | 1.5852E-04 | -4.121E-05 | -6.6365E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.48 | mm | 0.118 | printed | head of Example 4 |
| f_1 | focal length of element 1 |  | 117.92 | mm | 2.41 | printed | text after Table 4, f/f1 = 0.25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent as a cylinder with a radius of 110 mm along the long side of the picture, says
  the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
