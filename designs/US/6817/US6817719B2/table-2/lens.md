# Digital projector lens, focal length 60 mm, for an intermediate image

- lens: US6817719B2/table-2
- source: US6817719B2
- example: TABLE 2 (FIG. 10), projection optics 16
- type: projection fixed
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The projection lens of a digital projector. In front of it a mirror lens makes a copy of the chip in
natural size, and this lens throws the copy onto the screen. The table here runs from the screen to
the copy. By Carl Zeiss Jena.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text. The picture chip is 18.5 mm × 13.9 mm or 26.4 mm × 19.8 mm, and the
  intermediate picture has the same size.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.417 | 5 | 1.850254 / 32.1699 | patent surface 124 |
| 2 | 202.45 | 2.2 | air | patent surface 123 |
| 3 | 27.12 | 7 | 1.617999 / 63.3335 | patent surface 122 |
| 4 | -342.74 | 2.2 | 1.717359 / 29.5128 | patent surface 121 |
| 5 | 18.361 | 8.85 | air | patent surface 120 |
| 6 | -50.036 | 2.2 | 1.620040 / 36.3665 | patent surface 119 |
| 7 | 21.066 | 12 | 1.617999 / 63.3335 | patent surface 118 |
| 8 | -53.434 | 6.8 | air | patent surface 117 |
| 9 | -22.786 | 3.6 | 1.558361 / 54.1572 | patent surface 116 |
| 10 | 83.089 | 13 | 1.617999 / 63.3335 | patent surface 115 |
| 11 | -42.048 | 0.1 | air | patent surface 114 |
| 12 | 103.131 | 10 | 1.803181 / 46.3799 | patent surface 113 |
| 13 | -90.065 | 0.1 | air | patent surface 112 |
| 14 | 39.999 | 14 | 1.803181 / 46.3799 | patent surface 111 |
| 15 | 34.478 | 12.18 | air | patent surface 110 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the intermediate picture | screen far away | 12.18 | mm | 0.1 | printed | TABLE 2, row 110 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the surfaces from the intermediate picture (110 to 124), and its table runs
  that way. The order is turned round here. The printed signs of the radii already hold for light
  from the screen: only with these signs does the picture lie at the printed 12.18 mm.
- Left out: TABLE 1, the mirror lens with a flat-convex lens and a silvered meniscus. The table does
  not print the index of the two glass cubes of 65 mm in its path. With an index near 1.45 the copy
  is sharp at the printed place and has the magnification -1.000.
- US7001026B2 is from the same family and has the same two tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
