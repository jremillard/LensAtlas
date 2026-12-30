# Camera lens, 3 elements, 100 mm

- lens: US5606461A/embodiment-3
- source: US5606461A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Behind stop triplet lens". It has 3 elements and
1 aspheric surface. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.2707 | 9.375 | 1.78797 / 47.53 | element 1 |
| 2 | 67.6404 | 2.8125 | air |  |
| 3 | -101.7311 | 3.125 | 1.58518 / 30.24 | element 2, asphere |
| 4 | 25.1153 | 4.0625 | air |  |
| 5 | 50.9466 | 6.25 | 1.53636 / 40.57 | element 3 |
| 6 | -57.0113 | 3.125 | air |  |
| 7 | infinity | 77.0633 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -12.99 | 1.772E-07 | 1.244E-09 | -5.044E-12 | 1.744E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 77.0633 | mm | 0.6 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K. The table has K.
- The patent text prints radius 1 as 27.2707 and the image distance as 97.0633. With 29.2707 the
  image distance is 77.064 and the focal length 100.00, the round value of the other embodiments: in
  both numbers one digit, 7 or 9, is misprinted.
- No F-number and no field angle are printed for this embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
