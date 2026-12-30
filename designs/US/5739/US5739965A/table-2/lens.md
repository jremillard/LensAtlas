# Camera lens, 2 elements, 25.3 mm

- lens: US5739965A/table-2
- source: US5739965A
- example: Table II in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.3
- half_field_deg: 37.25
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
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.439 | 1.4 | 1.49244 / 57.6 | element 1 |
| 2 | 4.58 | 1.66 | air |  |
| 3 | 37.913 | 1.6 | 1.49244 / 57.6 | element 2 |
| 4 | -30.538 | 21.351 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.645396E-04 | -1.93124E-05 | 1.29464E-07 | 8.07664E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.3 | mm | 0.101 | printed | Table II in text.md |
| bf | paraxial focus from the last surface |  | 21.351 | mm | 0.0854 | printed | Table II in text.md |
| f_front | focal length of the front element |  | 68.52 | mm | 0.274 | printed | Table II in text.md |
| f_rear | focal length of the rear element |  | 34.61 | mm | 0.138 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constants of the patent are 1 for a sphere; the usual constant used here is one less.
- The F-number is not printed.
- The film is bent with a radius of 100 mm, hollow towards the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
