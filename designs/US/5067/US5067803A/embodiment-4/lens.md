# Wide-angle lens for panoramic pictures, 2 elements, 25.3 mm

- lens: US5067803A/embodiment-4
- source: US5067803A
- example: Embodiment 4
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.3
- wavelength_um: 0.5876
- reading: AI

## Description

Two plastic meniscus lenses that bend around the stop, for cheap cameras that take long panoramic
pictures. It is a Hypergon with aspheric faces and slightly different halves. From the patent
"Photographic wide angle lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.211 | 2.24 | 1.49116 / 57.8 |  |
| 2 | 4.496 | 2.6 | air | asphere |
| 3 | infinity | 2.5 | air | stop |
| 4 | -4.225 | 2.1 | 1.49116 / 57.8 |  |
| 5 | -4.034 | 19.355 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.461587 | 1.1565E-03 | -6.751E-05 | 8.5132E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.3 | mm | 0.101 | printed | Table 4 |
| bf | back focal length |  | 19.355 | mm | 0.0774 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: a picture in the text, with "K is eccentricity" and coefficients a1, a2, a3. K
  is taken as the conic constant and the coefficients as those of y⁴, y⁶ and y⁸, as in the other
  embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
