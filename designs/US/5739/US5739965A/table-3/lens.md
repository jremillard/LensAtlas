# Camera lens, 2 elements, 25 mm

- lens: US5739965A/table-3
- source: US5739965A
- example: Table III in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for simple cameras by Fuji, from the patent "Wide angle lens system for camera".
It has two plastic lenses. Both have positive power. The stop stands in front, so the lens can be
used in very flat cameras.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.289 | 1.3 | 1.49244 / 57.6 | element 1 |
| 2 | 4.481 | 1.39 | air |  |
| 3 | 17.55 | 1.9 | 1.49244 / 57.6 | element 2 |
| 4 | 767.04 | 20.655 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -71159.06 | 7.62047E-04 | -6.10663E-05 | 3.1639E-06 | -7.98321E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Table III in text.md |
| bf | paraxial focus from the last surface |  | 20.655 | mm | 0.0826 | printed | Table III in text.md |
| f_front | focal length of the front element |  | 62.89 | mm | 0.252 | printed | Table III in text.md |
| f_rear | focal length of the rear element |  | 36.44 | mm | 0.146 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constants of the patent are 1 for a sphere; the usual constant used here is one less.
- The F-number is not printed.
- The film is bent with a radius of 85 mm, hollow towards the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
