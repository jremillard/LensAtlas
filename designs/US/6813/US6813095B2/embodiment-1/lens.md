# Two-lens phone camera lens

- lens: US6813095B2/embodiment-1
- source: US6813095B2
- example: Embodiment 1
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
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
| 1 | 1.42888 | 0.8 | 1.583/30 | asphere |
| 2 | 1.06418 | 0.258407 | air | asphere |
| 3 | infinity | 0.113172 | air | stop |
| 4 | -3.05437 | 1.5 | 1.491/57.8 | asphere |
| 5 | -1.01521 | 2.311178 | air | asphere |
| 6 | infinity | 0.5 | 1.5168/64.2 | cover glass, BK7 |
| 7 | infinity | 0.5 | air |  |

Materials are index / Abbe number. The index of BK7 is not printed; it is the catalog value.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.989835 | 1.30777E-04 | 4.69131E-02 | -5.95449E-02 | 3.18246E-02 |
| 2 | 2.652753 | 7.06296E-02 | -7.512E-01 | 3.15965E+00 | -7.80125E+00 |
| 4 | 0 | -1.32464E-01 | 3.15963E-01 | -2.81043E-02 | 7.47579E-01 |
| 5 | -1.991559 | -1.74528E-01 | -3.95452E-02 | 5.48341E-02 | -5.70755E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number and the field are not in the text.
- The focal lengths of the two lenses are printed as -37.5 and 2.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
