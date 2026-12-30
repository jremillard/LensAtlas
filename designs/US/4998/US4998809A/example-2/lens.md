# Image stabilizer in front of a zoom lens, 4 elements

- lens: US4998809A/example-2
- source: US4998809A
- example: Example 2 in text.md
- type: afocal attachment
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An image stabilizer by Canon Kabushiki Kaisha from the patent "Image-stabilizing optical device". A
negative group (surfaces 1 to 6) and a positive lens (surfaces 7 to 8) of equal and opposite focal
length sit in front of a photographic lens. The light enters and leaves parallel. If the camera
shakes, the positive lens turns about a point and the picture stays in place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.09 | 11 | 1.71299 / 53.8 | element 1 |
| 2 | 615.56 | 0.2 | air |  |
| 3 | 165.19 | 3.2 | 1.66672 / 48.3 | element 2 |
| 4 | 53.34 | 11.45 | air |  |
| 5 | -128.58 | 2.8 | 1.6968 / 55.5 | element 3 |
| 6 | 82.33 | 6.71 | air |  |
| 7 | 82.62 | 10.3 | 1.60311 / 60.7 | element 4, asphere |
| 8 | -150.8 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.845E-07 | 5.776E-11 | -6.777E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of surfaces 1 to 6 |  | -90 | mm | 0.36 | printed | Example 2 in text.md |
| f2 | focal length of surfaces 7 to 8 |  | 90 | mm | 0.36 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints only "Aspheric" for the radius of surface 7. Its radius of 82.62 stands with the
  aspheric terms.
- The photographic lens behind it (FIG. 10) is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
