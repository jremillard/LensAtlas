# Wide-angle lens for panoramic pictures, 2 elements, 25.299 mm

- lens: US5067803A/embodiment-2
- source: US5067803A
- example: Embodiment 2
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.299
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
| 1 | 4.801 | 2.6 | 1.49116 / 57.8 | asphere |
| 2 | 5.286 | 1.5 | air |  |
| 3 | infinity | 1.33 | air | stop |
| 4 | -6.913 | 2 | 1.49116 / 57.8 |  |
| 5 | -5.775 | 19.85 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.164363 | -5.9171E-04 | 4.516E-05 | -1.9878E-06 |
| 5 | 0.26989 | -8.0269E-04 | 8.0728E-06 | -2.3897E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.299 | mm | 0.101 | printed | Table 2 |
| bf | back focal length |  | 19.85 | mm | 0.0794 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: a picture in the text, with "K is eccentricity" and coefficients a1, a2, a3. K
  is taken as the conic constant and the coefficients as those of y⁴, y⁶ and y⁸. With this meaning
  the pictures of Embodiments 1 to 3 are the sharpest over the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
