# Lens of a disposable camera, 2 plastic elements, 30.35 mm, f/9.2

- lens: US5631777A/example-3
- source: US5631777A
- example: Example 3
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.35
- f_number: 9.2
- half_field_deg: 36.1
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
- Half field: 36.1 degrees.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.785 | 1.2 | 1.492 / 57 | element 1, plastic, asphere |
| 2 | 5.492 | 1.1 | air |  |
| 3 | -42.166 | 1.5 | 1.492 / 57 | element 2, plastic |
| 4 | -19.132 | 0.1 | air |  |
| 5 | infinity | 26.74 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.58342 | 2.9454E-04 | 7.6304E-05 | -7.4335E-06 | 2.4943E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.35 | mm | 0.121 | printed | head of Example 3 |
| f_1 | focal length of element 1 |  | 48.17 | mm | 0.43 | printed | text after Table 3, f/f1 = 0.63 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** A8 of surface 1 is printed as +0.74335 x 10^-5. With a minus sign the
  picture is ten times sharper over the field, and the light on the axis comes together as in the
  other examples. All of them have a minus sign there.
- The table was read by an AI from the text of the patent and traced before it was taken.
