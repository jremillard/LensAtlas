# Camera lens, 2 elements, 32.47 mm

- lens: US5739965A/table-1
- source: US5739965A
- example: Table I in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.47
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for simple cameras by Fuji, from the patent "Wide angle lens system for camera".
It has two plastic lenses. The first has almost no power and only corrects the errors of the second.
The stop stands in front, so the lens can be used in very flat cameras.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1, at the vertex of the first lens, as the text says.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.309 | 1.5 | 1.49116 / 57.8 | element 1, asphere |
| 2 | 4.654 | 0.9 | air |  |
| 3 | 198.555 | 1.5 | 1.49116 / 57.8 | element 2, asphere |
| 4 | -14.089 | 29.571 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 6.44698 | -6.37315E-03 | 9.68608E-05 | -5.71697E-04 |
| 3 | 3673.719 | 7.81309E-04 | 1.41142E-04 | -5.48809E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.47 | mm | 0.13 | printed | Table I in text.md |
| bf | paraxial focus from the last surface |  | 29.571 | mm | 0.19482 | printed | Table I in text.md |
| f_front | focal length of the front element |  | -312.24 | mm | 1.25 | printed | Table I in text.md |
| f_rear | focal length of the rear element |  | 26.85 | mm | 0.107 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constants are printed 7.44698 and 3674.719 for a formula in which a sphere has 1. The
  usual constant is one less. Only so is the lens sharp: the constant and the first term of surface
  1 then nearly cancel.
- The F-number is not printed. Up to about f/11 the light comes together; beyond a height of 1.9 mm
  surface 1 ends.
- The film is bent with a radius of 100 mm, hollow towards the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
