# Wide-angle lens for panoramic pictures, 2 elements, 25.234 mm

- lens: US5067803A/embodiment-1
- source: US5067803A
- example: Embodiment 1
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.234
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
| 1 | 4.417 | 2.24 | 1.49116 / 57.6 | asphere |
| 2 | 4.741 | 1.99 | air |  |
| 3 | infinity | 3.34 | air | stop |
| 4 | -4.997 | 2.07 | 1.49116 / 57.6 |  |
| 5 | -4.478 | 19.274 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.097305 | -2.0105E-04 | 1.8751E-05 | 2.2238E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.234 | mm | 0.101 | printed | Table 1 |
| bf | back focal length |  | 19.274 | mm | 0.06 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: a picture in the text, with "K is eccentricity" and coefficients a1, a2, a3. K
  is taken as the conic constant and the coefficients as those of y⁴, y⁶ and y⁸. With this meaning
  the pictures of Embodiments 1 to 3 are the sharpest over the field.
- The film is curved, hollow towards the lens. The table prints its radius as R = -100 mm. The text
  says that it can be bent as a cylinder in the direction of the film or as a sphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
