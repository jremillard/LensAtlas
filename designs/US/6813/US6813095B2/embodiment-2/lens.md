# Two-lens phone camera lens

- lens: US6813095B2/embodiment-2
- source: US6813095B2
- example: Embodiment 2
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for phones and small cameras with two lenses. The first is a weak negative meniscus,
the second, behind the stop, gives nearly all the power. All four faces are aspheric. The cover
glass of the sensor is part of the table. From E-Pin Optical Industry.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.54589 | 0.75 | 1.583/30 | asphere |
| 2 | 1.09497 | 0.307272 | air | asphere |
| 3 | infinity | 0.16629 | air | stop |
| 4 | -2.38316 | 1.375 | 1.51633/64.1 | asphere |
| 5 | -0.99183 | 2.396941 | air | asphere |
| 6 | infinity | 0.625 | 1.5168/64.2 | cover glass, BK7 |
| 7 | infinity | 0.625 | air |  |

Materials are index / Abbe number. The index of BK7 is not printed; it is the catalog value.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.38759 | 2.922E-02 | 2.354E-02 | -3.5834E-02 | 3.2315E-02 |
| 2 | 2.842662 | 1.1403E-01 | -5.272025E-01 | 2.8131E+00 | -6.9866E+00 |
| 4 | 0 | -1.19044E-01 | 2.39381E-01 | -3.27872E-01 | 1.20281E+00 |
| 5 | -2.640205 | -2.75025E-01 | 7.29738E-02 | -3.55038E-02 | -2.60056E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.0128 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number and the field are not in the text.
- The focal lengths of the two lenses are printed as -16.6 and 2.46 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
